import json
out={}
def stats(p):
    o=op(p)
    if not o: return 'MISSING'
    try:
        a=o.numpyArray()
        if a is None: return 'none'
        import numpy as np
        return {'mean':round(float(a.mean()),4),'std':round(float(a.std()),4),'wh':[o.width,o.height]}
    except Exception as e: return 'ERR:'+repr(e)[:40]
out['video']=stats('/project1/MediaPipe/video')
out['zz_cam']=stats('/project1/zz_cam')
out['zz_mix']=stats('/project1/zz_mix')
out['zz_hud']=stats('/project1/zz_hud')
# hands
h=op('/project1/MediaPipe/hands')
try:
    j=json.loads(h.text); gr=j.get('gestureResults',{})
    out['landmarks']=len(gr.get('landmarks',[]))
    out['resolution']=j.get('resolution',{})
except Exception as e: out['hands']='ERR:'+repr(e)[:40]
mp=op('/project1/MediaPipe')
out['mp_allowcook']=mp.allowCooking
out['mp_enable']=str(mp.par.enable.eval()) if hasattr(mp.par,'enable') else '?'
out['winop']=str(op('/project1/win_fullscreen').par.winop.eval())
print('DC'+json.dumps(out))
