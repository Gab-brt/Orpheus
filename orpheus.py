"""Orpheus pour Windows. Service privé de la fenêtre d'application."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import subprocess,sys,secrets,json,time,os,re,tempfile,threading,traceback,urllib.parse,ctypes
from pathlib import Path
root=Path(__file__).resolve().parent
os.chdir(root)
ui=root/'ui'
library=ui/'music'
library.mkdir(exist_ok=True)
(root/'models').mkdir(exist_ok=True)
python=root/'runtime/python.exe'
if not python.exists():python=Path(sys.executable).with_name('python.exe')
prefs=root/'progression.json'
prefix='/'+secrets.token_urlsafe(24)+'/'
lock=threading.Lock()
last=time.monotonic()
job=''
def catalog():
    return [json.loads(f.read_text(encoding='utf8')) for f in sorted(library.glob('*.info'),key=lambda p:-p.stat().st_mtime)]
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*a):pass
    def reply(self,data,kind='application/json',code=200):
        if not isinstance(data,bytes):data=json.dumps(data).encode()
        self.send_response(code)
        self.send_header('Content-Type',kind)
        self.send_header('Content-Length',str(len(data)))
        self.send_header('Cache-Control','no-store')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Content-Security-Policy',"default-src 'self'; frame-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; media-src blob:; frame-ancestors 'self'; object-src 'none'; base-uri 'none'")
        self.end_headers()
        try:self.wfile.write(data)
        except OSError:pass
    def check(self):
        global last
        if self.headers.get('Host')!=host or not self.path.startswith(prefix) or self.headers.get('Origin',origin)!=origin:return False
        last=time.monotonic()
        return True
    def do_GET(self):
        if not self.check():return self.reply({},code=404)
        key=self.path[len(prefix):] or 'index.html'
        if key=='status':return self.reply({'status':job})
        if key=='catalog':
            songs=catalog()
            (root/'start.log').write_text(time.ctime()+' | Bibliothèque ouverte | '+str(len(songs))+' morceaux',encoding='utf8')
            return self.reply(songs)
        if key=='prefs':return self.reply(prefs.read_bytes() if prefs.exists() else {'lists':[],'passed':[]})
        if key=='orpheus.ico':return self.reply((root/key).read_bytes(),'image/x-icon')
        if key in ['index.html','player.html','style.css','app.js'] or re.fullmatch(r'(?:music/[0-9a-f]{24}|practice/(?:index|lesson[0-9]+))\.json',key):
            f=ui/key
            if f.is_file():return self.reply(f.read_bytes(),{'.js':'text/javascript; charset=utf-8','.html':'text/html; charset=utf-8','.css':'text/css','.json':'application/json'}[f.suffix])
        self.reply({},code=404)
    def do_POST(self):
        global job,last
        if not self.check() or self.headers.get('X-Orpheus')!='1':return self.reply({},code=403)
        key=self.path[len(prefix):]
        size=int(self.headers.get('Content-Length',0))
        if key=='prefs' and 0<size<2000000:
            data=json.loads(self.rfile.read(size))
            if not isinstance(data.get('lists'),list) or not isinstance(data.get('passed'),list):return self.reply({},code=400)
            tmp=prefs.with_suffix('.tmp')
            tmp.write_text(json.dumps(data),encoding='utf8');tmp.replace(prefs)
            return self.reply({'ok':True})
        if key!='import' or not 0<size<=300000000:return self.reply({'error':'Fichier vide ou supérieur à 300 Mo.'})
        if not lock.acquire(False):return self.reply({'error':'Une analyse est déjà en cours.'})
        try:
            name=urllib.parse.unquote(self.headers.get('X-Name',''))
            ext=Path(name).suffix.lower()
            if ext not in ['.mp3','.html','.htm','.ogg','.flac','.m4a','.wav','.aac']:return self.reply({'error':'Format non reconnu.'})
            with tempfile.TemporaryDirectory(dir=root) as tmp:
                file=Path(tmp)/('audio'+ext)
                with file.open('wb') as f:
                    while size:
                        chunk=self.rfile.read(min(1024**2,size))
                        if not chunk:raise ValueError()
                        f.write(chunk);size-=len(chunk)
                with open('analysis.log','w',encoding='utf8') as log:
                    p=subprocess.Popen([str(python),'-X','utf8','-u','import_song.py',str(file),Path(name).stem[:220]],stdout=subprocess.PIPE,stderr=log,encoding='utf8',creationflags=subprocess.CREATE_NO_WINDOW)
                    for line in p.stdout:job=line.strip()
                    if p.wait()!=0:return self.reply({'error':job[5:] if job.startswith('FAIL ') else 'Impossible de lire ce morceau. Vérifie le format et la durée.'})
                    return self.reply({'duplicate':job=='DUP'})
        except Exception:return self.reply({'error':'Import impossible. Vérifie le fichier et l’espace disponible.'})
        finally:
            job='';last=time.monotonic();lock.release()

def launch():
    browser=next(p for p in (Path(os.environ['ProgramFiles(x86)'])/'Microsoft/Edge/Application/msedge.exe',Path(os.environ['ProgramFiles'])/'Google/Chrome/Application/chrome.exe') if p.exists())
    subprocess.Popen([str(browser),'--app='+origin+prefix,'--no-first-run','--no-default-browser-check','--start-maximized','--user-data-dir='+str(root/'window')])

if __name__=='__main__':
    try:
        if '--test' in sys.argv:
            prefs=root/'test-progress.json'
        server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
        host='127.0.0.1:'+str(server.server_port)
        origin='http://'+host
        if '--test' in sys.argv:print(origin+prefix,flush=True)
        else:launch()
        server.timeout=2
        while lock.locked() or time.monotonic()-last<150:server.handle_request()
        server.server_close()
    except Exception:
        (root/'start.log').write_text(traceback.format_exc(),encoding='utf8')
        ctypes.windll.user32.MessageBoxW(None,'Le démarrage a échoué. Consulte start.log dans le dossier Orpheus.','Orpheus',16)
