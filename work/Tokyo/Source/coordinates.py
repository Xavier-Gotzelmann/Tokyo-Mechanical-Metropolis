"""Short-baseline WGS84 tangent plane in metres. X points east, Y north."""
from math import radians,cos,sin,pi
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
WORK=ROOT.parents[1]/'work'
ATLAS=ROOT/'Atlas'
ASSETS=ROOT/'Assets'
LON,LAT=139.75,35.68
e2=0.00669437999014
d=1-e2*sin(radians(LAT))**2
EAST=pi/180*6378137*cos(radians(LAT))/d**0.5
NORTH=pi/180*6378137*(1-e2)/d**1.5
def xy(lon,lat):
    return (lon-LON)*EAST,(lat-LAT)*NORTH
def ll(x,y):
    return round(x/EAST+LON,7),round(y/NORTH+LAT,7)
