import json
out={}
wr=op('/project1/MediaPipe/webBrowser1/webrender1')
# achar seletor de camera no MediaPipe COMP
mp=op('/project1/MediaPipe')
cams=[]
for pg in mp.pars():
    nm=pg.name.lower()
    if any(k in nm for k in ['cam','webcam','device','video','source']):
        try:
            cams.append((pg.name, str(pg.eval())[:40], (list(pg.menuLabels)[:6] if pg.isMenu else 'notmenu')))
        except Exception as e: cams.append((pg.name,'ERR',''))
out['mp_cam_pars']=cams
# pulsar reload
try:
    wr.par.reload.pulse(); out['reloaded']=True
except Exception as e: out['reload_err']=repr(e)[:60]
print('RW'+json.dumps(out))
