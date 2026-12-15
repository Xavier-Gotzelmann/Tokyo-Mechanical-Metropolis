from transit import *
from photography import area,atelier
def build():
    atelier(14,key=77,fill=36,rim=61,world=.427,exposure=-.574,mist=None,aim=(0,0,.371))
    with group('00  /  Photography'):
        area('North edge',(.337,.74,1.461),(0,0,.72),.48,8.3,'FFDEA6',.27)
    cam('13  /  Passage',[(1,(1,-119,280),(0,0,0),46,4.71,1.61,0),(12,(0,-101,280),(0,0,0),46,8.3,1.41,0),(24,(-1,-83,280),(0,0,0),46,4.21,1.31,0)])
    limb(46)
