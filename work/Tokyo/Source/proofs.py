"""Frame contact sheets for review of blocking, focus and continuity."""
from coordinates import *
from PIL import Image,ImageDraw,ImageFont
import sys
def sheet(entries,path,width=416,cols=3,labels=True):
    height=round(width*9/16)
    margin=6
    lines=(len(entries)+cols-1)//cols
    out=Image.new("RGB",(margin+cols*(width+margin),margin+lines*(height+margin)),(19,21,22))
    pen=ImageDraw.Draw(out)
    font=ImageFont.truetype(str(ASSETS/'Type'/'Cormorant-610.ttf'),18)
    for j,(source,label) in enumerate(entries):
        x,y=margin+j%cols*(width+margin),margin+j//cols*(height+margin)
        with Image.open(source) as im:out.paste(im.resize((width,height),Image.Resampling.LANCZOS),(x,y))
        if labels:
            pen.text((x+9,y+6),label,'#fff0d0',font,stroke_width=2,stroke_fill='#161410')
    out.save(path,quality=95,subsampling=0)
if __name__=='__main__':
    stage,name,frames,columns,width=sys.argv[1:]
    files=[WORK/stage/name/('%04d.png'%int(n)) for n in frames.split(',')]
    sheet([(f,f.stem) for f in files],WORK/'previews'/(name+'.jpg'),int(width),int(columns))
