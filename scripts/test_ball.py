import json
out={}
zm=op('/project1/zz_mode'); lvl=op('/project1/zz_ball_op')
# simula troca de modo: dispara flash agora
zm.store('flash_frame', absTime.frame)
out['opacity_logo_apos']=round(lvl.par.opacity.eval(),3)
out['ball_res']=[op('/project1/zz_ball').width, op('/project1/zz_ball').height]
out['view_res']=[op('/project1/zz_view').width, op('/project1/zz_view').height]
out['view_in']=[c.path.split('/project1/')[-1] for c in op('/project1/zz_view').inputs]
print('TB'+json.dumps(out))
