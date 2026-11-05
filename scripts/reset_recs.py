import json
out={}
for nm in ['zz_rec_hands','zz_rec_ctrl','zz_rec_gest']:
    o=op('/project1/'+nm)
    if o and hasattr(o.par,'reset'):
        try: o.par.reset.pulse(); out[nm]='reset'
        except Exception as e: out[nm]='ERR'
out['mode']=op('/project1/zz_mode')['mode'].eval()
print('RR'+json.dumps(out))
