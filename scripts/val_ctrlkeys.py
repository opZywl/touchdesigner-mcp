import json
o={}
o['speed_reads_lag']='zz_ctrl_lag' in op('/project1/zz_audiotest').par.speed.expr
o['speed_uses_calib']='zz_calib' in op('/project1/zz_ctrl').par.value0.expr
o['hand_left_uses_Leftness']='Leftness' in op('/project1/zz_hands').par.value1.expr
o['keys']=op('/project1/zz_okey').par.keys.eval()
t=op('/project1/zz_okey_exec').text
o['exec_okbcd']=all(x in t for x in ['ko','kk','kb','kc','kd'])
o['zz_visual']=op('/project1/zz_visual')['v'].eval()
o['zz_calib_neutral']=round(op('/project1/zz_calib')['neutral'].eval(),3)
o['indicator']=op('/project1/zz_modetext').par.text.eval()[:55]
o['ge_active']=str(op('/project1/zz_gesture_exec').par.active.eval())
o['gestures']=all(x in op('/project1/zz_gesture_exec').text for x in ['Victory','Closed_Fist','Pointing_Up','ILoveYou'])
print('VAL'+json.dumps(o))
