import json
out={}
rm=[]
for nm in ['zz_rec_test','zz_rec_speed','zz_rec_hands','zz_rec_ctrl','zz_rec_gest']:
    o=op('/project1/'+nm)
    if o:
        try: o.destroy(); rm.append(nm)
        except Exception: pass
out['removed']=rm
try:
    project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); out['save']='ok'
except Exception as e: out['save']='ERR:'+repr(e)
print('FS'+json.dumps(out))
