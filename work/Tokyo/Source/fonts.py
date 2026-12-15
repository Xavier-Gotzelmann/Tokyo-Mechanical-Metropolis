"""Cache the two OFL typefaces used for cut brass legends and optical titles."""
from acquire import download
from coordinates import ASSETS
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
import hashlib, json
files={'shipporiminchob1':'ShipporiMinchoB1-Bold.ttf','cormorantgaramond':'CormorantGaramond[wght].ttf'}
def fetch():
    digests={}
    for family,file in files.items():
        folder=ASSETS/'Type'/family
        folder.mkdir(parents=True,exist_ok=True)
        for name in (file,'OFL.txt'):
            u='https://raw.githubusercontent.com/google/fonts/main/ofl/'+family+'/'+name
            download(u,folder/name)
            digests[u]=hashlib.sha256((folder/name).read_bytes()).hexdigest()
        if '[' in file:
            face=TTFont(folder/file)
            instantiateVariableFont(face,{'wght':610},inplace=True)
            face.save(ASSETS/'Type'/'Cormorant-610.ttf')
    (ASSETS/'Type'/'sources.json').write_text(json.dumps(digests,indent=2))
if __name__=='__main__':fetch()
