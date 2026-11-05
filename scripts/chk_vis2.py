import json
out={}
asp=op('/project1/audiospect1')
try: asp.cook(force=True)
except Exception: pass
out['asp_chans']=asp.numChans
out['asp_chan_names']=[c.name for c in asp.chans()][:4]
out['in_chan_names']=[c.name for c in op('/project1/zz_spotify_in').chans()]
out['resample_chans']=op('/project1/resample1').numChans
out['ball_opacity_now']=round(op('/project1/zz_ball_op').par.opacity.eval(),3)
print('CV2'+json.dumps(out))
