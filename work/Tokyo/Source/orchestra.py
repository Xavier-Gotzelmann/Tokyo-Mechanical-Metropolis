from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
import json,hashlib,urllib.request,urllib.parse,time,os
from coordinates import WORK
audio=WORK/'sound'
tree=json.loads((audio/'tree.json').read_text())
lib=audio/'vsco'
def select(p):
    if p=='LICENSE':return True
    if not p.lower().endswith('.wav'):return False
    if p.startswith(('Strings/Cello Section/','Strings/Viola Section/','Strings/Violin Section/','Strings/Solo Contrabass/','Strings/Harp/','Brass/F Horn/sus/','Woodwinds/Flute/expvib/','Percussion/Marimba/','Percussion/Glock/')):return True
    if p.startswith('Percussion/Timpani/'):return not '/Rolls/' in p and ('_v3_' in p or '_v5_' in p)
    if not p.startswith('Percussion/'):return False
    return p.split('/')[1].startswith(('Ratchet1','Anvil','LogDrum','Brake','susCymb1-cresc-Short','susCymb1-hit_pp','BellTree_Stroke1','BDrumNewhit','Claves','TB_hit_','gongHit','gongscrape_pp','cymbal-crash1_mp','Triangle3-HitM','vibraring','Tumba-Hit'))
def fetch(entry):
    name=entry['path']
    path=lib/name
    if path.exists() and path.stat().st_size==entry['size']:return
    for attempt in range(4):
        try:
            prefix='https://raw.githubusercontent.com/sgossner/VSCO-2-CE/'+tree['sha']+'/'
            if attempt%2:prefix='https://raw.githubusercontent.com/sgossner/VSCO-2-CE/master/'
            req=urllib.request.Request(prefix+urllib.parse.quote(name),headers={'User-Agent':'TokyoFilm-SampleCache/1.0'})
            buf=urllib.request.urlopen(req,timeout=40).read()
            assert hashlib.sha1(b'blob '+str(len(buf)).encode()+b'\0'+buf).hexdigest()==entry['sha']
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(buf)
            return
        except Exception as e:
            if attempt==3:print('Failed',name,repr(e),flush=True)
            else:time.sleep(.55*(attempt+1))
if __name__=='__main__':
    items=[v for v in tree['tree'] if select(v['path'])]
    print(len(items),round(sum(v['size'] for v in items)/1e6),'MB',flush=True)
    with ThreadPoolExecutor(max_workers=5) as pool:
        for k,t in enumerate(as_completed([pool.submit(fetch,it) for it in items])):
            t.result()
            if k%50==0:print(k,flush=True)
    print('Complete',len(list(lib.rglob('*.wav'))),flush=True)
