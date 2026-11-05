import json
out={}
# remove loopback de teste e para o arquivo
t=op('/project1/zz_tmp_out')
if t: t.destroy(); out['tmp_out']='removido'
zt=op('/project1/zz_audiotest')
if zt: zt.par.play=False; out['file']='parado'
out['spotify_in_warn']=op('/project1/zz_spotify_in').warnings()[:80]
out['out_warn']=op('/project1/zz_audioout').warnings()[:80]
print('CT'+json.dumps(out))
