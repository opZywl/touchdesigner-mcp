import json
o={}
o['speed_expr']=op('/project1/zz_audiotest').par.speed.expr
o['speed_mode']=op('/project1/zz_audiotest').par.speed.mode.name
o['calib_expr']=op('/project1/zz_ctrl').par.value0.expr
o['calib_mode']=op('/project1/zz_ctrl').par.value0.mode.name
o['hand_expr']=op('/project1/zz_hands').par.value1.expr
o['hand_mode']=op('/project1/zz_hands').par.value1.mode.name
ex=op('/project1/zz_okey_exec')
o['okey_active']=str(ex.par.active.eval())
o['okey_text']=ex.text[:500]
ge=op('/project1/zz_gesture_exec')
o['ge_active']=str(ge.par.active.eval())
o['ge_text']=ge.text[:600]
o['calib_neutral']=round(op('/project1/zz_calib')['neutral'].eval(),4)
o['zz_visual']=op('/project1/zz_visual')['v'].eval()
print('EXPR'+json.dumps(o))
