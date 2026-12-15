"""Acquire a regional OSM snapshot, preserve provenance and check the publisher's digest."""
import hashlib, pathlib, requests, json, re
from datetime import datetime,timezone
ROOT=pathlib.Path(__file__).resolve().parents[1]
ATLAS=ROOT/"Atlas"
URL="https://download.bbbike.org/osm/bbbike/Tokyo/"

def download(url, target):
    if target.exists(): return
    print("GET",url,flush=True)
    with requests.get(url,stream=True,timeout=(12,120),headers={"User-Agent":"MechanicalTokyo/1.0 offline cartography"}) as r:
        r.raise_for_status()
        temp=target.with_suffix(target.suffix+'.part')
        with temp.open("wb") as file:
            for part in r.iter_content(1024*512): file.write(part)
        temp.replace(target)
def main():
    ATLAS.mkdir(exist_ok=True)
    for name in ('Tokyo.poly','CHECKSUM.txt','Tokyo.osm.pbf'):
        download(URL+name,ATLAS/name)
    pbf=ATLAS/'Tokyo.osm.pbf'
    checks=(ATLAS/'CHECKSUM.txt').read_text()
    digest=' '.join(s for s in checks.splitlines() if 'Tokyo.osm.pbf' in s)
    print((ATLAS/'Tokyo.poly').read_text()[:600],digest)
    meta=dict(source=URL+pbf.name,attribution="© OpenStreetMap contributors, via BBBike.org",licence="https://opendatacommons.org/licenses/odbl/1-0/",bytes=pbf.stat().st_size,retrieved=datetime.fromtimestamp(pbf.stat().st_mtime,timezone.utc).isoformat(),sha256=hashlib.file_digest(pbf.open('rb'),'sha256').hexdigest())
    for size,algo in ((32,'md5'),(40,'sha1'),(64,'sha256'),(128,'sha512')):
        hashes=re.findall(r'\b[0-9a-fA-F]{%d}\b'%size,digest)
        if hashes:
            actual=hashlib.file_digest(pbf.open('rb'),algo).hexdigest()
            if actual not in hashes: raise ValueError('Check snapshot / publisher digest '+actual)
            meta['verified_'+algo]=actual
    print(meta)
    (ATLAS/'provenance.json').write_text(json.dumps(meta,indent=2),encoding='utf8')
if __name__=='__main__':main()
