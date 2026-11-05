import json
out={}
wr=op('/project1/MediaPipe/webBrowser1/webrender1')
try: out['url']=wr.par.url.eval()[:90]
except Exception: pass
def stats(p):
    o=op(p); a=o.numpyArray()
    return {'mean':round(float(a.mean()),4),'std':round(float(a.std()),4)} if a is not None else 'none'
out['video']=stats('/project1/MediaPipe/video')
h=op('/project1/MediaPipe/hands')
try: out['landmarks']=len(json.loads(h.text).get('gestureResults',{}).get('landmarks',[]))
except Exception: out['landmarks']='?'
print('CAR'+json.dumps(out))
