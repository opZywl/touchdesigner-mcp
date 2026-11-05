import td, json
out={}
p1=op('/project1')
out['spotify_in_exists']=bool(op('/project1/zz_spotify_in'))
out['spotify_in_device']=op('/project1/zz_spotify_in').par.device.eval() if op('/project1/zz_spotify_in') else None
# tentar criar pitch de varias formas
try:
    ps=p1.create(td.audiopitchshiftCHOP)
    out['create_noname']='ok: '+ps.path
    ps.name='zz_pitch'
    out['pitch_pars']=[pg.name for pg in ps.pars() if any(k in pg.name.lower() for k in ['pitch','trans','semi','shift','octave','ratio','mix','wet'])]
except Exception as e:
    out['create_noname']='ERR:'+repr(e)[:120]
print('TP'+json.dumps(out))
