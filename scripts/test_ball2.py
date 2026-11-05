import json
out={}
lvl=op('/project1/zz_ball_op')
# eval da opacity: TD avalia a expressao (que usa absTime no escopo dele)
out['opacity_now']=round(lvl.par.opacity.eval(),4)  # ~0 (sem flash recente)
out['opacity_expr']=lvl.par.opacity.expr[:70]
out['opacity_mode']=lvl.par.opacity.mode.name
b=op('/project1/zz_ball')
out['ball_fill']=[round(b.par.fillcolorr.eval(),2),round(b.par.fillcolorg.eval(),2),round(b.par.fillcolorb.eval(),2)]
out['ball_res']=[b.width,b.height]
out['view_res']=[op('/project1/zz_view').width,op('/project1/zz_view').height]
out['gesture_has_flash']= 'flash_frame' in op('/project1/zz_gesture_exec').text
out['ge_active']=str(op('/project1/zz_gesture_exec').par.active.eval())
print('TB2'+json.dumps(out))
