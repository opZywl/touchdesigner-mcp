import json
out={}
dest='C:/Users/lucas/Downloads/AudioMixerNew.toe'
try:
    saved=project.save(dest)
    out['save']='ok'
    out['saved_to']=dest
    out['now_project']=project.name
except Exception as e:
    out['save']='ERR:'+repr(e)
print('SV'+json.dumps(out))
