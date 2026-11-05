import json
out={}
removed=[]
for nm in ['zz_rec_hands','zz_rec_gest','zz_rec_ctrl','zz_probe_keys','zz_probe_speed','zz_probe_speed2','zz_probe_devs','zz_probe_in','zz_probe_adin','zz_probe_adin2','zz_tmp_out']:
    o=op('/project1/'+nm)
    if o:
        try: o.destroy(); removed.append(nm)
        except Exception: pass
out['removed']=removed
# salvar
dest='C:/Users/lucas/Downloads/AudioMixerNew.toe'
try:
    project.save(dest); out['save']='ok -> '+dest
except Exception as e: out['save']='ERR:'+repr(e)
print('CS'+json.dumps(out))
