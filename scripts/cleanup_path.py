import json
out={}
# remover gravadores de diagnostico
for nm in ['zz_rec_in','zz_rec_n8','zz_probe_trail']:
    o=op('/project1/'+nm)
    if o:
        try: o.destroy(); out[nm]='removido'
        except Exception as e: out[nm]='ERR:'+repr(e)
    else: out[nm]='ja_inexistente'
# limpar storage temporario
try: op('/project1').unstore('hp'); out['unstore']='ok'
except Exception: pass
# caminho do projeto atual
out['project_path']=project.folder+'/'+project.name
out['project_name']=project.name
# confirmar que a cadeia de audio segue intacta
for p in ['zz_audiotest','zz_filter','zz_audioout','zz_cam','zz_mix','win_fullscreen']:
    out['has_'+p]= bool(op('/project1/'+p))
print('CP'+json.dumps(out))
