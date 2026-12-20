"""Download Rhubarb Lip Sync (free, MIT, github.com/DanielSWolf/rhubarb-lip-sync) into tools/rhubarb/.
usage: python scripts/get_rhubarb.py      -> prints the path of the rhubarb executable"""
import io, os, platform, stat, sys, urllib.request, zipfile

VER = '1.13.0'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEST = os.path.join(ROOT, 'tools', 'rhubarb')


def exe_path():
    name = 'rhubarb.exe' if os.name == 'nt' else 'rhubarb'
    if os.environ.get('RHUBARB') and os.path.exists(os.environ['RHUBARB']):
        return os.environ['RHUBARB']
    for d, _, fs in os.walk(DEST):
        if name in fs:
            return os.path.join(d, name)
    return None


def fetch():
    osn = {'Windows': 'Windows', 'Darwin': 'macOS'}.get(platform.system(), 'Linux')
    url = f'https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v{VER}/Rhubarb-Lip-Sync-{VER}-{osn}.zip'
    print('downloading', url)
    data = urllib.request.urlopen(url, timeout=300).read()
    os.makedirs(DEST, exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        for m in z.infolist():                       # refuse paths that would escape tools/rhubarb
            t = os.path.realpath(os.path.join(DEST, m.filename))
            if not t.startswith(os.path.realpath(DEST) + os.sep) and t != os.path.realpath(DEST):
                raise SystemExit('bad path in archive: ' + m.filename)
        z.extractall(DEST)
    p = exe_path()
    if p and os.name != 'nt':
        os.chmod(p, os.stat(p).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    return p


def ensure():
    return exe_path() or fetch()


if __name__ == '__main__':
    p = ensure(); print(p or 'rhubarb not available'); sys.exit(0 if p else 1)
