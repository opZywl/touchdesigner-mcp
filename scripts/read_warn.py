import json
out={}
for nm in ['zz_tmp_out','zz_spotify_in','zz_audioout']:
    o=op('/project1/'+nm)
    if o:
        try: out[nm+'_warn']=o.warnings()[:300]
        except Exception as e: out[nm+'_warn']='ERR:'+repr(e)
        try: out[nm+'_err']=o.errors()[:300]
        except Exception as e: out[nm+'_err']='ERR:'+repr(e)
print('RW'+json.dumps(out))
