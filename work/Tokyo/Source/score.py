"""The tide clock • through-composed cue, 48 bars @ 120, with the pulse suspended at the moat."""
from acoustic import *

# Each bass line carries an inner two-part suspension and a singing upper voice.
# Four-part fingering is written at concert pitch, double bass to violin.
score=[
# pickup in the dark
(0,    [38,45,57,64],.18),
(2,    [33,45,59,62],.31),
# bay
(4,    [26,45,54,64],.58),
(6,    [31,43,59,62],.54),
(8,    [35,42,57,66],.65),
(10,   [33,52,55,62],.52),
(11,   [33,52,55,61],.61),
# tower
(12,   [28,47,55,66],.73),
(14,   [26,45,54,71],.71),
(16,   [36,43,59,64],.72),
(18,   [31,50,59,66],.81),
(20,   [33,45,59,62],.88),
(21,   [33,52,57,61],.74),
# five crossing plates
(22,   [35,42,57,66],.46),
(24,   [31,43,59,62],.48),
(26,   [30,45,54,64],.53),
(28,   [28,47,55,66],.64),
(30,   [30,49,54,59],.70),
(31,   [30,49,52,58],.86),
# skyline
(32,   [35,47,57,66],.91),
(34,   [33,50,54,64],.84),
(36,   [31,43,59,66],.95),
(38,   [28,47,55,62],.84),
(40,   [33,52,57,62],.98),
(41,   [33,52,55,61],.85),
# map
(42,   [31,50,59,66],.86),
(44,   [33,52,55,62],.79),
(46,   [26,45,54,64],.57),
# moat
(48,   [38,45,57,64],.23),
(51.5, [36,48,55,64],.21),
(54,   [31,43,57,62],.26),
(56,   [33,45,55,64],.43),
# electric town
(57,   [28,47,55,66],.62),
(59,   [33,45,57,61],.58),
(61,   [30,50,57,64],.73),
(63,   [35,42,57,66],.75),
(65,   [31,50,55,64],.74),
(66,   [33,52,55,61],.62),
# temple
(67,   [26,45,53,64],.52),
(69,   [26,48,55,64],.44),
(71,   [34,41,57,62],.66),
(73,   [31,50,58,65],.61),
(75,   [33,45,55,62],.70),
(76,   [33,52,55,61],.80),
# skytree
(77,   [35,42,57,66],.84),
(79,   [31,50,59,66],.94),
(81,   [30,45,62,64],.96),
(83,   [28,47,55,66],.93),
(85,   [33,52,59,62],1.02),
(86,   [33,49,55,64],1.05),
(87,   [26,45,59,62],1.08),
(88,   [26,43,55,62],.86),
(89,   [26,45,54,64],.87),
(92.0, [38,45,57,62],.37),
(95.7,[38,45,57,62],0)]
def harmony(t):
    return next(notes for start,notes,v in reversed(score) if start<=t)
def bowed():
    R.seed(759)
    group=['bs','vc','va','vl']
    for j,inst in enumerate(group):
        for i,(t,power,dyn) in enumerate(score[:-1]):
            n=power[j]
            span=score[i+1][0]-t
            # Held pitches bridge harmonies. Tremolo and a second stand supply the lift.
            if i and score[i-1][1][j]==n and i%2 and t not in (4,22,32,42,48,57,67,77,89):continue
            if i+2<len(score) and score[i+1][1][j]==n and i%2==0 and score[i+1][0] not in (4,22,32,42,48,57,67,77,89):span=score[i+2][0]-t
            attack=.142 if span<1.8 else .42 if dyn<.51 else .246
            if t==0:attack=1.61
            release=.43 if dyn<.43 else .324
            lead=min(t,R.uniform(.108,.212))
            d=span+lead+release*.71
            if score[i+1][0] in (22,32,48,57,67,77,89) and score[i+1][0]==t+span:
                d-=.235 if t<76 else .121
                release=.27
            if t>91:release=2.51
            base=dyn*[.544,.457,.314,.267][j]
            if j==3 and t in (0,48,54,67,69):continue
            if 47<t<57 and j<2:base*=.75
            dyncurve=[(0,.849),(.19,R.uniform(.749,.943)),(.59,1.0),(.82,.898),(1,.715)]
            vel=.13 if dyn<.669 else .91
            play(inst,t-lead,n,d,base,'orchestra',vel=vel,a=attack,r=release,curve=dyncurve,detune=R.uniform(-2.5,2.5),low=6523 if dyn>.76 else 4514,width=.86)
            if dyn>.555 and j:
                play(inst,t-lead+.027,n,d+.056,base*.496,'orchestra',pan=default_pan[inst]+R.uniform(-.11,.18),vel=1-vel,a=attack+.087,r=release,curve=dyncurve,other=1,low=5295,width=.838,detune=R.uniform(-7,7))
            if ((8<=t<12 or 17<t<22 or 29<=t<32 or 38<=t<44 or 65<=t<67 or 73<=t<88) and j==2):
                play('vat',t-.134,n+12,d,.12*dyn,'orchestra',a=.281,r=.26,vel=.67,curve=[(0,.32),(.56,.81),(.93,1.)],pan=-.36)
            if j==0 and dyn>.333:
                # Just the floor of the instrument, under the recorded bass.
                z=seconds(d)
                v=.136*dyn*np.sin(tau*pitch(n)*z+.3)
                place('orchestra',env(split(v),.197,.38),t-.118,1,standard=False)
    save('orchestra')

def bridges():
    # Countermelody for two horn players, in the middle register.
    horns=[(4.18,50,1.97,.24),(6.11,47,1.9,.26),(8,54,1.57,.294),(9.49,52,1.65,.276),(10.88,49,1.17,.264),
        (12,47,1.72,.326),(13.51,50,2.07,.32),(15.44,52,1.94,.394),(17.1,55,1.11,.361),(18,59,1.8,.419),
        (19.54,57,2.34,.478),(29.96,54,1.13,.23),(31,49,.91,.281),(32.05,47,2.77,.448),
        (34.48,54,1.64,.378),(35.88,55,1.58,.42),(37.23,57,.931,.39),(38,59,1.16,.423),(38.91,55,1.18,.366),
        (40,52,1.97,.447),(42,47,2.13,.378),(44,45,2.13,.319),(46,50,1.87,.311),
        (60.95,54,1.55,.157),(62.41,57,1.038,.18),(63.37,59,1.64,.19),(65,55,.944,.26),
        (66,52,.86,.22),(70.98,50,1.851,.228),(72.92,53,2.07,.268),(75,52,1.96,.352),
        (76.98,47,1.19,.457),(77.93,54,1.145,.454),(78.93,55,1.831,.54),(80.48,59,.75,.553),
        (81,62,2.182,.601),(83.04,59,1.86,.565),(84.61,57,1.45,.581),(85.88,61,1.28,.595),
        (87,62,1.937,.586),(89,50,4.81,.454)]
    for t,n,d,g in horns:
        for j in (0,1):
            play('hr',t-.16+j*.033,n,d+.199,g*(.783-.33*j),'brass',pan=.245-j*.193,vel=.16 if g<.48 else .52,
                 a=.253 if d>1.4 else .122,r=.344 if t!=89 else 2.46,detune=2.7-6*j,other=j,low=3791,
                 curve=[(0,.58),(.4,1),(.77,.87),(1,.61)])
    save('brass')

def spiccato():
    R.seed(682)
    for i,(t,ns,dyn) in enumerate(score[:-1]):
        if t<4 or 46<=t<57 or 67<=t<71 or t>=87:continue
        d=score[i+1][0]-t
        # Two interleaved figures. Subdivision accents travel across the bar.
        if 21<t<32 or 57<=t<67:
            pattern=[(0,0,1),(.38,1,.57),(.75,0,.732),(.996,1,.682),(1.244,2,.45),(1.506,0,.835),(1.75,1,.414)]
        elif t<12 or 41<t<46 or 70<t<75:
            pattern=[(0,0,.715),(.756,1,.55),(1.25,0,.647),(1.761,1,.367)]
        elif t>=77:
            pattern=[(0,0,1),(.25,1,.461),(.503,2,.571),(.75,0,.892),(1.0,1,.54),(1.248,0,.536),(1.502,2,.787),(1.75,1,.66)]
        else:
            pattern=[(0,0,1),(.49,1,.564),(.747,0,.727),(1.248,1,.841),(1.499,2,.676),(1.754,1,.416)]
        for j,(offset,voice,g) in enumerate(pattern):
            if offset>d-.092:continue
            start=t+offset+R.uniform(-.013,.016)-.014
            key=ns[voice]+(12 if voice==0 else 0)
            inst=('vcs','vcs','vas')[voice] if t>=12 else ('vcp','vap','vap')[voice]
            if (22<=t<32 or 57<=t<67) and voice:inst=('vcp','vap','vlp')[voice]
            level=dyn*g*.62
            play(inst,start,key,.681 if voice==0 else .478,level,'pulses',vel=g,rr=1+(i+j)%2,low=5250,width=.72)
            if voice==0:
                play('bss' if t>=12 else 'bsp',start+.012,ns[0],.652,level*.823,'pulses',vel=g,rr=1+j%2,low=2733)
            elif t in (12,16,18,28,32,34,36,38,40,57,61,64,75,77,79,81,83,85,86):
                play('vls',start-.019,key+12,.417,level*.601,'pulses',vel=.36,rr=1+j%2,low=5581,pan=-.277)
    save('pulses')
