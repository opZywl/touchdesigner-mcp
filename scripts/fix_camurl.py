import json
import urllib.parse as up
out={}
wr=op('/project1/MediaPipe/webBrowser1/webrender1')
url=wr.par.url.eval()
cam=op('/project1/MediaPipe').par.Webcam.eval()
out['cam_param']=cam
out['old_url']=url[:90]
parts=up.urlsplit(url)
q=dict(up.parse_qsl(parts.query))
q['Webcam']=cam
newq=up.urlencode(q)
newurl=up.urlunsplit((parts.scheme,parts.netloc,parts.path,newq,parts.fragment))
wr.par.url=newurl
wr.par.reload.pulse()
out['new_url']=newurl[:110]
print('FCU'+json.dumps(out))
