import json
out={}
def m(p):
    o=op(p); a=o.numpyArray()
    return round(float(a.mean()),4) if a is not None else -1
out['video_1']=m('/project1/MediaPipe/video')
# landmarks
h=op('/project1/MediaPipe/hands')
try: out['landmarks']=len(json.loads(h.text).get('gestureResults',{}).get('landmarks',[]))
except Exception: out['landmarks']='?'
# circle: tem param fill?
b=op('/project1/zz_ball')
out['circle_pars']=[p.name for p in b.pars() if any(k in p.name.lower() for k in ['fill','border','shape','soft','aspect'])][:12]
try: b.cook(force=True)
except Exception: pass
out['ball_mean_forced']=m('/project1/zz_ball')
# audio ainda toca?
out['audio_in']=m('/project1/zz_spotify_in')
print('DST'+json.dumps(out))
