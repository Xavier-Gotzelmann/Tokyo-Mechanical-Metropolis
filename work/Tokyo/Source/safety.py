"""Laptop telemetry. No driver, power plan, daemon or BIOS changes."""
import os,time,subprocess,psutil,json,shutil
from datetime import datetime,timezone
from coordinates import WORK,ROOT
import pynvml as nv
def utc():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')
def probe():
    d={'at':utc(),'ram_free_mb':psutil.virtual_memory().available//1048576,'disk_free_gb':round(shutil.disk_usage(ROOT).free/1e9,1),'cpu_load':psutil.cpu_percent()}
    power=psutil.sensors_battery()
    if power: d.update(ac=power.power_plugged,battery=power.percent)
    try:
        nv.nvmlInit()
        gpu=nv.nvmlDeviceGetHandleByIndex(0)
        mem=nv.nvmlDeviceGetMemoryInfo(gpu)
        d.update(device=nv.nvmlDeviceGetName(gpu),gpu_c=nv.nvmlDeviceGetTemperature(gpu,0),gpu_load=nv.nvmlDeviceGetUtilizationRates(gpu).gpu,vram_mb=mem.used//1048576,vram_total_mb=mem.total//1048576)
        try: d['gpu_watts']=round(nv.nvmlDeviceGetPowerUsage(gpu)/1000,1)
        except nv.NVMLError: pass
        nv.nvmlShutdown()
    except nv.NVMLError: d['gpu_c']=None
    return d
def supervise(args,tag,log=None):
    """Gate launches, pause producer at frame boundaries, and cool if sustained high load."""
    (WORK/'log').mkdir(parents=True,exist_ok=True)
    gate=WORK/('hold-'+str(os.getpid()))
    out=WORK/'log'/(log or (tag+'.log'))
    env={**os.environ,'TOKYO_GATE':str(gate),'PYTHONUTF8':'1'}
    env.pop('PYTHONPATH',None)
    high=0
    hold=False
    child=None
    with out.open('a',encoding='utf8') as console,(WORK/'log'/'telemetry.jsonl').open('a',encoding='utf8') as met:
        print('LAUNCH',utc(),args,file=console,flush=True)
        while True:
            snap=probe()
            temp=snap.get('gpu_c') or 0
            high=high+1 if temp>=79 else 0
            if temp>=82 or high>=3 or (not child and temp>=78):hold=True
            if temp<=71:hold=False
            hold=hold or (not snap.get('ac',True)) or snap['ram_free_mb']<420 or snap['disk_free_gb']<12
            if snap.get('gpu_c') is None and not child and os.getenv('TOKYO_ALLOW_UNMONITORED')!='1':raise RuntimeError('No GPU temperature reading')
            if hold:gate.write_text(json.dumps(snap))
            else:gate.unlink(missing_ok=True)
            snap.update(tag=tag,hold=hold)
            print(json.dumps(snap),file=met,flush=True)
            if not hold and not child:
                child=subprocess.Popen(args,env=env,stdout=console,stderr=subprocess.STDOUT,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
            if child:
                try:
                    code=child.wait(timeout=3)
                    break
                except subprocess.TimeoutExpired: pass
            else: time.sleep(5)
    gate.unlink(missing_ok=True)
    return dict(exit=code,log=str(out),last=out.read_text('utf8',errors='replace').splitlines()[-18:])
if __name__=='__main__':print(json.dumps(probe()))
