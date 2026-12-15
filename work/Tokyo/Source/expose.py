"""Resumable native-HD Cycles batches. The controller only fills missing or invalid frame numbers."""
from reel import *
from safety import probe
def progress():
    expected={**{n:p.frames for n,p in plates.items()},**{k:b-a+1 for k,(a,b) in masks.items()}}
    exposed={k:len(list((WORK/'hd'/k).glob('????.png'))) for k in expected}
    path=WORK/'log'/'frames.jsonl'
    rows=path.read_text('utf8').splitlines() if path.exists() else []
    logs=[json.loads(t) for t in rows if '"stage": "hd"' in t]
    eta=0
    for k,n in expected.items():
        vals=[x['seconds'] for x in logs if x['plate']==k]
        if not vals:continue
        mean=sum(vals[1:])/len(vals[1:]) if len(vals)>1 else vals[0]
        eta+=mean*(n-exposed[k])
    pct=sum(exposed.values())/sum(expected.values())*100
    return dict(completed=exposed,frames=sum(exposed.values()),expected=sum(expected.values()),percentage=round(pct,1),remaining_minutes=round(eta/60),finish_at=(datetime.datetime.now()+datetime.timedelta(seconds=eta)).isoformat(timespec='minutes'))
def batch_list():
    for key in ('limb','lid'):
        yield key,list(range(masks[key][0],masks[key][1]+1))
    for key,p in plates.items():
        for f in range(1,p.frames+1,72):yield key,list(range(f,min(p.frames+1,f+72)))
def run_batches():
    note('Full-resolution queue',progress())
    for key,fs in batch_list():
        if (WORK/'HOLD').exists():return
        note('Batch',key,fs[0],fs[-1],probe())
        run(key,'hd',fs)
        note('Checkpoint',progress())
    p=progress()
    assert p['frames']==p['expected']
    note('Complete',p)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='status':print(progress())
    else:
        # Scope the request to this queue. Keep the display and all power limits unchanged.
        import ctypes
        es=ctypes.windll.kernel32.SetThreadExecutionState
        if probe().get('ac',False):es(0x80000001)
        try:run_batches()
        finally:es(0x80000000)
