"""Installation facultative dans gpu/ pour Python 3.12 x64 sous Windows."""
import hashlib, json, shutil, sys, tempfile, urllib.request, zipfile
from pathlib import Path

def install():
    if sys.version_info[:2]!=(3,12) or sys.platform!='win32' or sys.maxsize<2**32:
        sys.exit('Python 3.12 x64 pour Windows requis.')
    root=Path(__file__).resolve().parent
    target=root/'gpu'
    if target.exists():sys.exit('Un dossier gpu existe déjà. Installation annulée.')
    if shutil.disk_usage(root).free<13_000_000_000:sys.exit('Prévoir au moins 13 Go libres.')
    with urllib.request.urlopen('https://pypi.org/pypi/onnxruntime-gpu/1.23.2/json',timeout=60) as response:
        ort=next(x['url'] for x in json.load(response)['urls'] if x['filename'].endswith('cp312-cp312-win_amd64.whl'))
    packages=[
        (ort,'fe925a84b00e291e0ad3fac29bfd8f8e06112abc760cdc82cb711b4f3935bd95'),
        ('https://download-r2.pytorch.org/whl/cu128/torch-2.8.0%2Bcu128-cp312-cp312-win_amd64.whl',
         '0ad925202387f4e7314302a1b4f8860fa824357f9b1466d7992bf276370ebcff')]
    with tempfile.TemporaryDirectory(dir=root) as temp:
        path=Path(temp)/'package.whl'
        for url,key in packages:
            print('Téléchargement de',url.split('/')[-1],flush=True)
            with urllib.request.urlopen(url,timeout=180) as src,path.open('wb') as dest:
                shutil.copyfileobj(src,dest,1024**2)
            with path.open('rb') as f:
                if hashlib.file_digest(f,'sha256').hexdigest()!=key:raise ValueError('Téléchargement incorrect.')
            with zipfile.ZipFile(path) as wheel:wheel.extractall(Path(temp)/'gpu')
        (Path(temp)/'gpu').rename(target)
    print('Modules GPU installés. Utilise le test dans Réglages.')
if __name__=='__main__':install()
