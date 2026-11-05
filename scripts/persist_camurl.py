import json
import urllib.parse as up
out={}
wr=op('/project1/MediaPipe/webBrowser1/webrender1')
url=wr.par.url.eval()
cam=op('/project1/MediaPipe').par.Webcam.eval()
parts=up.urlsplit(url)
q=dict(up.parse_qsl(parts.query))
q['Webcam']=cam
newurl=up.urlunsplit((parts.scheme,parts.netloc,parts.path,up.urlencode(q),parts.fragment))
wr.par.url=newurl
# tambem o reloadsrc (algumas versoes usam) se existir
if hasattr(wr.par,'reloadsrc'):
    try: wr.par.reloadsrc=newurl
    except Exception: pass
out['new_url']=newurl[:80]
# salvar SEM reload
try:
    project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); out['save']='ok'
except Exception as e: out['save']='ERR:'+repr(e)
print('PCU'+json.dumps(out))
