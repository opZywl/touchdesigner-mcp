import json
out={}
def m(p):
    o=op(p);
    if not o: return 'MISS'
    a=o.numpyArray(); return round(float(a.mean()),4) if a is not None else -1
out['video']=m('/project1/MediaPipe/video')
out['audio_in']=m('/project1/zz_spotify_in')
b=op('/project1/zz_ball')
def ts(pn,v):
    try: setattr(b.par,pn,v); return True
    except Exception: return False
ts('radiusunit','fraction'); ts('radiusx',0.3); ts('radiusy',0.3)
ts('centerx',0.5); ts('centery',0.5); ts('fillalpha',1.0)
try:
    b.par.fillcolorr.expr='0.0'; b.par.fillcolorg.expr='1.0'; b.par.fillcolorb.expr='0.0'
except Exception: pass
try: b.cook(force=True)
except Exception: pass
out['ball_centered_big']=m('/project1/zz_ball')
print('CT2'+json.dumps(out))
