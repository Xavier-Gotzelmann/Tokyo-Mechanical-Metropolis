"""Timing in local frames and OSM survey centres. One surrounding workbench, eleven plates."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Plate:
    name:str
    japanese:str
    seconds:int
    scale:float  # Render metres per cartographic metre
    lon:float=0
    lat:float=0
    reach:int=0
    detail:int=0
    @property
    def frames(self):return 24*self.seconds
plates={
    'winder':Plate('The tide clock','潮',4,.016),
    'bay':Plate('Tokyo Bay','東京湾',8,.00076,139.76390,35.63642,3450,1100),
    'tower':Plate('Tokyo Tower','東京タワー',10,.0018,139.7454437,35.6585752,2170,550),
    'shibuya':Plate('Shibuya','渋谷',10,.009,139.7005723,35.6594821,700,185),
    'shinjuku':Plate('Shinjuku','新宿',10,.00165,139.6917108,35.6895023,2250,670),
    'atlas':Plate('Edo','江戸',6,.000105,139.750,35.679,9100,1700),
    'palace':Plate('Imperial Palace','皇居',9,.0046,139.7546955,35.6799749,1680,400),
    'akiba':Plate('Akihabara','秋葉原',10,.008,139.771244,35.6982,820,180),
    'asakusa':Plate('Asakusa','浅草',10,.008,139.7966562,35.7139335,850,160),
    'skytree':Plate('Tokyo Skytree','東京スカイツリー',12,.00115,139.81070,35.710063,2680,560),
    'seal':Plate('Tokyo','東京',7,.008)
}
inserts={'limb':Plate('Transit','目盛',1,.0034),'lid':Plate('Shutter','戸',1,.008)}
def timeline():
    f=1
    for name,p in plates.items():
        yield name,f,f+p.frames-1
        f+=p.frames
FRAMES=sum(p.frames for p in plates.values())
