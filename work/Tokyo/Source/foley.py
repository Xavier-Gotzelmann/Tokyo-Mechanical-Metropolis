"""Acoustic cues tied to the catches in the plate animations, in seconds at 24p."""
from acoustic import *
from functools import lru_cache
def dent(t,amt=.21,pan=0.,size=1.,wood=False,weight=1.):
    f=R.uniform(.89,1.08)/size
    dur=.21*size
    s=seconds(dur)
    x=filt(noise_source(dur),min(13982,10143*f))*np.exp(-s/(.0030*size))*2.8
    x+=filt(noise_source(dur),[242,1956],'bandpass')*np.exp(-s/(.013*size))*.91
    for ff,level0,life in ([(498,.67,.018),(924,.638,.008),(1531,.52,.011),(2372,.28,.011),(3444,.23,.01)] if wood else
                             [(352,.37,.029),(1117,.55,.009),(2421,.337,.009),(3471,.221,.016),(5676,.114,.023),(7591,.086,.023)]):
        if ff*f>14232:continue
        x+=level0*np.sin(tau*f*ff*R.uniform(.932,1.07)*s)*np.exp(-s/(life*size))
    x+=np.sin(2*pi*181*f*s+.142)*.43*weight*np.exp(-s/.027)
    x=filt(x,7963 if not wood else 4543)
    # Elastic return of the pin and the fine chatter of the bearing seat.
    dt=at(.0047*size)
    x[dt:]+=x[:-dt]*.18
    dt=at(.0093*size)
    x[dt:]-=x[:-dt]*.13
    x=env(split(x),.00048,.063)
    place('contacts',x,t,amt,pan)
def pin(t,amt=.224,pan=0,scale=1,wood=False):
    dent(t-.031*scale,amt*.41,pan*.89,scale*.77,wood)
    dent(t,amt,pan,scale,wood)
    dent(t+.045*scale,amt*.331,pan,scale*.744,wood)
def seat(t,g=.543,pan=0,wood=False,mass=1):
    # A short paired pawl closes just before the larger part lands on its stop.
    pin(t-.071,g*.411,pan,1.31*mass,wood)
    s=seconds(.854)
    base=94*R.uniform(.86,1.163)/mass
    sweep=s+.94*.028*(1-np.exp(-s/.028))
    x=np.sin(tau*base*sweep)*np.exp(-s/.09)
    for k in [1.477,2.68,4.178,7.411,12.314]:
        x+=1.1/k**.734*np.sin(tau*k*base*sweep+.717)*np.exp(-s/(.127/(k**.44)))
    x+=filt(noise_source(.854),([426,2576] if wood else [391,4775]),'bandpass')*.94*np.exp(-s/.025)
    place('metal',env(split(x),.00178,.12),t-.007,g,pan)
    if not wood:
        rate=.376/mass*R.uniform(.871,1.29)
        hit(f'BrakeDrum1_Hammer_v{R.randint(1,3)}_Sum.wav',t+.008,.097*g,rate,'metal',pan,dur=.819,a=.005,r=.344,cut=3920,hp=490)
    else:
        hit(f'LogDrumLo_MedM_v2_rr{R.randint(1,2)}_Sum.wav',t+.006,.372*g,.633/mass,'metal',pan,dur=.747,cut=2713)
    dent(t+.133*mass,g*.224,pan,1.139*mass,wood)
def lift(start,end,g=.311,pan=0,wood=False,mass=1,teeth=13,stop=True):
    d=end-start
    # A slotted tooth only clicks when the ram traverses one division.
    n=round(teeth*min(1,d*.83))
    peak=2.25*n/max(d,.01)
    for i in range(max(3,n)):
        y=(i+.42)/max(3,n)
        a=np.arccos(1-2*y)/pi
        dent(start+a*d,g*R.uniform(.161,.35)*(.53+.62*sin(pi*a)),pan,scale_for_sound(wood)*mass,wood)
    s=seconds(d)
    u=s/d
    acceleration=np.maximum(0,np.sin(pi*u))
    p=np.cumsum(91/mass*(1+.641*acceleration+.068*u+.011*np.sin(u*32.)+.01*np.sin(u*51.)))*tau/SR
    motor=np.zeros_like(s)
    for k in ([1,1.22,2,3.71] if wood else [1,1.371,2.13,4.131,6.54,9.91]):
        motor+=(.557/k**.676)*np.cos(k*p+R.random())
    motor+=filt(noise_source(d),[74,646],'bandpass')*2.79
    grain=np.sin(peak*(1-np.cos(pi*u)))**2
    motor+=filt(noise_source(d),[580/mass,2380/mass],'bandpass')*(.312+.221*grain)
    x=np.power(acceleration,.623)*motor
    place('metal',env(split(x),.066,.078),start,g*.572,pan)
    if not wood:
        rate=R.uniform(.517,.934)/mass
        hit('Ratchet1-Fast_v1_rr1_Sum.wav',start,g*.079,rate,'contacts',pan,dur=d,a=d*.34,r=d*.32,cut=5446,hp=1064,width=.45,start=R.uniform(.04,.637))
    if stop:seat(end,g,pan,wood,mass)
def scale_for_sound(wood):
    return R.uniform(.803,1.394) if wood else R.uniform(.632,1.014)
def wind(t,d,g,pan,lo=135,hi=4232):
    s=seconds(d)
    u=s/d
    force=np.sin(pi*u)**2
    air=filt(noise_source(d),[lo,hi],'bandpass')*.319
    air+=filt(noise_source(d),[65,288],'bandpass')*1.026
    air+=filt(noise_source(d),[lo*.615,lo*1.495],'bandpass')*.78
    whine=np.cos(tau*227*(s+.62*d*(1-np.cos(u*pi/2))))*.039
    x=(air+whine)*force
    place('atmosphere',split(x),t,g,pan)
def water(t,d,g):
    s=seconds(d)
    for side in (-1,1):
        x=np.zeros_like(s)
        for cutoff,amp,tempo in [(124,.39,.26),(624,.18,.136),(1700,.173,.93),(5399,.031,.534)]:
            f=tempo*R.uniform(.857,1.114)
            a=.8+.23*np.sin(tau*s*f+R.random()*pi)+.16*np.sin(tau*s*f*.36)
            x+=amp*a*filt(noise_source(d),[.376*cutoff,cutoff],'bandpass',3)
        place('atmosphere',env(split(x),.529,1.156),t,g,.653*side)
    for j in range(round(d*8)):
        length=R.uniform(.083,.47)
        z=seconds(length)
        f=R.uniform(322,1325)
        signal=(np.sin(tau*f*z*(1+z*1.083))+noise_source(length)*.113)*np.exp(-z/(length*.109))
        place('atmosphere',env(split(signal),.002,.021),t+R.uniform(.25,d-.927),g*R.uniform(.017,.071),R.uniform(-.81,.81))
def train(t,d,g,direction=1):
    s=seconds(d)
    u=s/d
    center=d*.516
    travel=(s-center)*3.846/d
    delta=np.sqrt(1+travel**2)-1
    env1=np.maximum(0,np.sin(np.pi*u))**1.761
    pan=np.clip(direction*travel*.531,-.983,.983)
    z=s-.16*delta*d*.346
    # The contact wire sings above five blurred bogies.
    whine=.022*np.sin(tau*1376*z)+.0074*np.sin(tau*2047*z)+.043*np.sin(tau*319*z)
    air=filt(noise_source(d),[98,4320],'bandpass')*.341+filt(noise_source(d),751)*.796
    bass=filt(noise_source(d),[34,190],'bandpass')*2.47
    body=(air+bass+whine)*env1*(.83+.147*np.sin(tau*5.389*s)+.054*np.cos(tau*10.77*s))
    place('atmosphere',split(body),t,g,pan)
    for j in range(9):
        u=(j+.31)/9
        gain=g*.284*sin(u*pi)
        dent(t+u*d,gain,direction*(u-.5),1.889,True)
        dent(t+u*d+.067,gain*.78,direction*(u-.5),2.621,True)

def foley():
    def local(base):return lambda frame:base+(frame-1)/24
    # Clock spring, then the first turn of the cams.
    for i in range(8):
        pin(.127+.5*i,.166 if i%2==0 else .112,(-1)**i*.218,1.243 if i%2==0 else .874)
    lift(.042,2.64,.293,-.29,False,1.41,21,False)
    lift(1.44,3.83,.312,.34,False,1.045,33)
    seat(3.99,.422,mass=1.492)
    wind(2.982,1.59,.137,(-.31,.18),96,3231)
    # Submerged wheel train. Latched deck, traffic and boats.
    q=local(4)
    water(3.38,8.925,.066)
    lift(q(3),q(42),.129,-.44,False,.659,9)
    for j,pan in enumerate([-.34,.29]):
        lift(q(18+j*9),q(68+j*9),.226,pan,False,1.58,15)
    lift(q(30),q(101),.237,0,False,1.35,23)
    pin(q(112),.168,.35,1.521)
    train(8.31,3.15,.067,1)
    wind(10.868,1.835,.098,(.3,-.35))
    # Lattice, locking lower caissons, and the telescoping tip.
    q=local(12)
    for j in [0,1,2,3]:
        lift(q(4+3*j),q(86+3*j),.124,[-.48,.39,-.14,.21][j],False,1.274+.18*j,17+j)
    for a,b,g,pan,m in [(27,81,.179,-.148,1.392),(34,106,.187,.113,1.214),(87,162,.231,-.076,1.072),(128,193,.166,.169,.839)]:
        lift(q(a),q(b),g,pan,False,m,19)
    wind(21.383,1.174,.248,(-.77,.65),163,5631)
    # The sector wheel indexes the crossing, then the ivory keys.
    q=local(22)
    for j in range(8):pin(q(26+3.76*j),.096+.019*(j%3),.526*cos(j*pi/4),1.32+j*.046)
    for j in range(5):
        side=.531*cos(j*2*pi/5)
        lift(q(18+j*6),q(61+7*j),.121,side,False,1.357,12)
        for k in range(15):
            pin(q(63+7*j+k),.032+.017*R.random(),side*.946+.111*(k/14-.5),.652+.162*R.random(),True)
    lift(q(53),q(130),.149,.36,False,1.31,23)
    # Delicate footsteps moving across the sound field.
    for j in range(11):
        r=R.uniform(.24,.326)
        dest=R.uniform(-.72,.72)
        for i in range(12):
            dent(q(92)+.137*j+r*i,.032*R.uniform(.55,1.2),dest*(i/5.5-1),1.626*R.uniform(.81,1.11),True)
    wind(26.719,1.842,.078,(.692,-.552),211,1173)
    lift(q(153),q(194),.171,.2,False,.885,11)
    wind(31.372,1.11,.11,(.27,-.34))
    q=local(32)
    for a,b,g,pan,m,n in [(3,39,.133,-.536,.812,9),(24,98,.211,-.537,1.239,22),(59,120,.231,.394,1.576,21),(80,146,.197,-.223,1.437,21),(94,165,.19,.026,1.211,24),(107,185,.194,.487,1.184,25)]:
        lift(q(a),q(b),g,pan,False,m,n)
    wind(39.51,3.134,.102,(.31,-.226),107,1524)
    # Engraved map. The aerial move leaves room for wind and strings.
    wind(41.715,2.601,.102,(-.18,.52),124,2147)
    for i in range(7):dent(42.77+i*.304,.053,-.36+i*.119,1.351)
    wind(46.586,1.977,.101,(.459,-.404),92,2568)
    pin(47.943,.108,.131,1.687)
    water(47.016,10.218,.098)
    q=local(48)
    for a,b,g,p,m in [(4,67,.148,-.303,1.864),(12,75,.122,.351,1.563),(39,115,.116,.091,1.347)]:
        lift(q(a),q(b),g,p,True,m,14)
    wind(55.898,1.744,.137,(-.345,.299),134,2321)
    # Rail bridge in two directions and the alternating sign boxes.
    q=local(57)
    train(57.817,3.734,.187,1)
    for j in range(5):
        pan=(-1)**j*(.462+.054*j)
        lift(q(15+9*j),q(74+8*j),.129,pan,False,1.183+R.uniform(-.138,.184),10+j)
    for j in range(12):
        t=q(55+8.91*j)
        side=(-1)**j*R.uniform(.215,.719)
        lift(t-.568,t,.094,side,j%3==0,.746+R.uniform(-.129,.232),11,False)
        pin(t,.122,side,.834)
    train(64.724,3.614,.249,-1)
    wind(66.447,1.316,.211,(.731,-.547),184,3692)
    # Dry timber locks and a brass finial.
    q=local(67)
    for j in range(2):
        pin(67.501+.625*j,.072,(-1)**j*.286,1.146,True)
    lift(q(26),q(70),.176,-.115,True,1.278,10)
    for j in range(2):
        lift(q(55+j*2),q(93+j*3),.164,(-1)**j*.432,True,1.457+j*.16,8)
    for j in range(5):
        f=104+j*13
        lift(q(f),q(f+37),.169-.008*j,.282-j*.013,True,1.472-j*.102,9)
    lift(q(185),q(216),.121,.249,False,.762,11)
    wind(76.235,1.529,.146,(-.164,.18),141,1859)
    # The steel ribs and spiral observation deck resolve to one pin.
    q=local(77)
    seat(q(1),.309,.031,False,1.862)
    lift(q(6),q(35),.157,-.419,False,.978,11)
    for i in range(4):
        f=32+17*i
        lift(q(f),q(f+39),.205,(-1)**i*.317,False,1.664-i*.12,13)
    for a,b,g,m,p in [(95,138,.218,1.419,-.144),(111,147,.176,1.187,.132),(127,163,.16,1.121,-.201),(135,187,.193,1.17,.202),(143,179,.126,.898,.028),(176,221,.168,.771,.092)]:
        lift(q(a),q(b),g,p,False,m,15)
    wind(84.191,3.194,.136,(-.47,.41),146,1925)
    # Both leaves pass the lens and shut, followed by the title iris.
    for j in (-1,1):
        lift(88.261,88.934,.252,j*.477,False,1.327,16,False)
        wind(88.259,.819,.149,(j*.686,j*.124))
    seat(88.931,.576,0,False,1.742)
    pin(89.163,.173,-.03,.996)
    lift(89.219,90.526,.187,.035,False,1.274,21)
    for i in range(6):
        pin(91.062+.5*i,.075*(1-.091*i),(-1)**i*.135,1.184 if i%2==0 else .886)
if __name__=='__main__':
    foley()
    save('contacts','metal','atmosphere')
