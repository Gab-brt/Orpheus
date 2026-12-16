"""Orpheus pour Windows. Service privé de la fenêtre d'application."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import subprocess,sys,secrets,json,time,os,re,tempfile,threading,traceback,urllib.parse,ctypes
from pathlib import Path
root=Path(__file__).resolve().parent
os.chdir(root)
ui=root/'ui'
sys.path.insert(0,str(root))
import library16 as lib,base64
lib.music.mkdir(exist_ok=True,parents=True)
(root/'models').mkdir(exist_ok=True)
python=root/'runtime/python.exe'
if not python.exists():python=Path(sys.executable).with_name('python.exe')
prefs=root/'progression.json'
prefix='/'+secrets.token_urlsafe(24)+'/'
lock=threading.Lock()
last=time.monotonic()
job=''
def embedded_cover(file,track):
    if file.suffix not in ('.mp3','.m4a','.flac','.ogg'):return
    try:
        import imageio_ffmpeg
        image=file.with_name('cover.jpg')
        subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-nostdin','-v','error',
            '-protocol_whitelist','file','-format_whitelist','mp3,flac,ogg,mov,mp4,m4a,3gp,3g2,mj2',
            '-i',str(file),'-map','0:v:0','-frames:v','1','-vf','scale=600:600:force_original_aspect_ratio=decrease',
            '-q:v','3',str(image)],timeout=10,check=True,stderr=subprocess.DEVNULL,creationflags=lib.no_window)
        if image.is_file() and image.stat().st_size<2000000:
            dest=ui/'covers'/(track+'.jpg')
            dest.parent.mkdir(exist_ok=True)
            image.replace(dest)
    except Exception:pass


def catalog():
    return [json.loads(f.read_text(encoding='utf8')) for f in sorted(lib.music.glob('*.info'),key=lambda p:-p.stat().st_mtime)]
# Écriture atomique des corrections par titre, séparément des enregistrements.
scores=root/('test-partitions' if '--test' in sys.argv else 'partitions')
edit_lock=threading.RLock()
def score_path(key):
    match=re.fullmatch(r'score/(lesson[0-9]+|[0-9a-f]{24})',key)
    if match:
        return scores/(match.group(1)+'.json')

def write_score(file,data):
    if not isinstance(data,dict) or data.get('active') not in ('base','faithful','simple','personal'):
        raise ValueError()
    versions=data.get('versions')
    if not isinstance(versions,dict) or set(versions)-{'faithful','simple','personal'}:
        raise ValueError()
    for value in versions.values():
        hits=value['hits']
        beats=value['beats']
        if not isinstance(hits,list) or not isinstance(beats,list) or value.get('meter',4) not in (3,4,6) or len(beats)<4 or len(beats)%value.get('meter',4)!=1:
            raise ValueError()
        if not all(isinstance(t,(int,float)) and -60<t<700 for t in beats) or any(t>=u for t,u in zip(beats,beats[1:])):
            raise ValueError()
        for note in hits:
            if not isinstance(note,list) or len(note)<2 or note[1] not in ('kick','snare','tom1','tom2','tom3','ride','hat','foot','bell','clave','crash') or not 0<=note[0]<=601:
                raise ValueError()
    with edit_lock:
        scores.mkdir(exist_ok=True)
        tmp=file.with_suffix('.tmp')
        tmp.write_text(json.dumps(data,allow_nan=False,separators=(',',':')),encoding='utf8')
        tmp.replace(file)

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
        file=score_path(key)
        if file:
            with edit_lock:
                return self.reply(file.read_bytes() if file.is_file() else {})
        if key=='system':return self.reply(lib.status())
        if key=='config':return self.reply(lib.cfg)
        if re.fullmatch('compare/[a-f0-9]{24}',key):return self.reply(lib.summary(key.split('/')[1]))
        if key=='status':return self.reply({'status':job})
        if key=='catalog':
            songs=catalog()
            for entry in songs:
                if (ui/'covers'/(entry['id']+'.jpg')).is_file():entry['localCover']=True
            (root/'start.log').write_text(time.ctime()+' | Bibliothèque ouverte | '+str(len(songs))+' morceaux',encoding='utf8')
            return self.reply(songs)
        if key=='prefs':return self.reply(prefs.read_bytes() if prefs.exists() else {'lists':[],'passed':[]})
        if re.fullmatch(r'covers/(?:[0-9]{1,14}|[a-f0-9]{24})\.jpg',key):
            cover=ui/key
            if cover.is_file():return self.reply(cover.read_bytes(),'image/jpeg')
        if key=='orpheus.ico':return self.reply((root/key).read_bytes(),'image/x-icon')
        if key in ['index.html','player.html','kit.json','style.css','app.js','studio.js','studio.css','modern.css','modern.js','tour.js','tour.css'] or re.fullmatch(r'(?:(?:candidate|music)/[0-9a-f]{24}|practice/(?:index|lesson[0-9]+))\.json',key):
            f=ui/key
            if key.startswith('candidate/'):f=lib.pending/f.name
            if key.startswith('music/'):f=lib.music/f.name
            if f.is_file():return self.reply(f.read_bytes(),{'.js':'text/javascript; charset=utf-8','.html':'text/html; charset=utf-8','.css':'text/css','.json':'application/json'}[f.suffix])
        self.reply({},code=404)
    def do_POST(self):
        global job,last
        if not self.check() or self.headers.get('X-Orpheus')!='1':return self.reply({},code=403)
        key=self.path[len(prefix):]
        size=int(self.headers.get('Content-Length',0))
        file=score_path(key)
        if file:
            if not 0<size<=16000000:return self.reply({},code=413)
            try:
                write_score(file,json.loads(self.rfile.read(size)))
            except (ValueError,TypeError,KeyError,IndexError,OSError):
                return self.reply({},code=400)
            return self.reply({'ok':True})
        if key in ['albums','artwork'] and 0<size<2048:
            try:
                import urllib.request
                data=json.loads(self.rfile.read(size))
                def apple(path):
                    with urllib.request.urlopen('https://itunes.apple.com/'+path,timeout=12) as res:
                        return json.loads(res.read(2000000))['results']
                if key=='albums':
                    query=urllib.parse.urlencode(dict(term=data['term'][:160],entity='album',limit=10,country='US'))
                    return self.reply([dict(id=a['collectionId'],title=a['collectionName'],artist=a['artistName']) for a in apple('search?'+query)])
                album=str(data['id'])
                if not re.fullmatch('[0-9]{1,14}',album):raise ValueError()
                dest=ui/'covers'/(album+'.jpg')
                if not dest.is_file():
                    url=apple('lookup?id='+album)[0]['artworkUrl100'].replace('100x100bb','600x600bb')
                    if not re.match(r'https://[a-z0-9.-]+\.mzstatic\.com/',url):raise ValueError()
                    with urllib.request.urlopen(url,timeout=15) as res:raw=res.read(5000001)
                    if len(raw)>5000000 or not raw.startswith(b'\xff\xd8'):raise ValueError()
                    dest.parent.mkdir(exist_ok=True)
                    with edit_lock:
                        tmp=dest.with_suffix('.partial');tmp.write_bytes(raw);tmp.replace(dest)
                return self.reply(dict(ok=True))
            except Exception:return self.reply({'error':'Catalogue indisponible. Vérifie la connexion et réessaie.'})
        if key=='prefs' and 0<size<2000000:
            data=json.loads(self.rfile.read(size))
            if not isinstance(data.get('lists'),list) or not isinstance(data.get('passed'),list):return self.reply({},code=400)
            with edit_lock:lib.write(prefs,data)
            return self.reply({'ok':True})
        if not lock.acquire(False):return self.reply({'error':'Le moteur est déjà occupé.'})
        def notify(t):
            global job
            job=t
        try:
            if key in ['saveConfig','backup','restore','verify','repair','benchmark','accept','discard']:
                if not 0<size<32000:raise ValueError('Requête invalide.')
                data=json.loads(self.rfile.read(size))
                if key=='benchmark':return self.reply(lib.benchmark())
                if key in ['verify','repair']:return self.reply(lib.verify(key=='repair'))
                with edit_lock:
                    if key=='saveConfig':lib.config(data)
                    if key=='backup':return self.reply(dict(name=lib.backup()))
                    if key=='restore':return self.reply(dict(name=lib.restore(data['name'])))
                    if key=='accept':return self.reply(dict(name=lib.accept(data['id'])))
                    if key=='discard':
                        lib.check_id(data['id'])
                        for ext in ['.json','.info']:(lib.pending/(data['id']+ext)).unlink(missing_ok=True)
                    return self.reply(dict(ok=True))
            k=key[10:] if key.startswith('reanalyze/') else ''
            if k:lib.check_id(k)
            if (not k and key!='import') or not (0 if k else 1)<=size<=300000000:raise ValueError('Fichier invalide ou supérieur à 300 Mo.')
            name=urllib.parse.unquote(self.headers.get('X-Name',''))
            source=bool(size)
            flags=self.headers.get('X-Flags','ants')
            if k and not set(flags)&set('ants'):raise ValueError('Choisis au moins un élément.')
            ext=Path(name).suffix.lower() if source else '.mp3'
            if ext not in ['.mp3','.ogg','.flac','.m4a','.wav','.aac'] and (k or ext not in ['.html','.htm']):raise ValueError('Format non reconnu.')
            with tempfile.TemporaryDirectory(dir=root) as tmp:
                file=Path(tmp)/('audio'+ext)
                with file.open('wb') as f:
                    if not source:f.write(base64.b64decode(lib.load(lib.music/(k+'.json'))['audio'][2],validate=True))
                    while size:
                        chunk=self.rfile.read(min(1024**2,size))
                        if not chunk:raise ValueError('Fichier interrompu.')
                        f.write(chunk);size-=len(chunk)
                title=lib.load(lib.music/(k+'.info'))['title'] if k else Path(name).stem[:220]
                if lib.cfg['autoBackup'] and not k:
                    with edit_lock:lib.backup()
                existing=set(lib.music.glob('*.info')) if not k else set()
                result=lib.run(file,title,self.headers.get('X-Quality','standard'),notify,k,flags,source)
                if not k and not result['duplicate']:
                    added=set(lib.music.glob('*.info'))-existing
                    if len(added)==1:embedded_cover(file,added.pop().stem)
                return self.reply(result)
        except Exception as exc:
            return self.reply({'error':str(exc)[:240] or 'Échec de l’opération.'})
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
