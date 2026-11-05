import json
o={}
o['speed_modegated']= ('zz_mode' in op('/project1/zz_speed_ctrl').par.value0.expr) and ('null2' in op('/project1/zz_speed_ctrl').par.value0.expr)
o['kanye_speed_hand']= 'null2' in op('/project1/zz_audiotest').par.speed.expr
o['freq_hand']= 'null2' in op('/project1/zz_filter').par.cutofffrequency.expr
o['vol_hand']= 'null2' in op('/project1/zz_audioout').par.volume.expr
ge=op('/project1/zz_gesture_exec'); t=ge.text if ge else ''
o['gesture_active']=str(ge.par.active.eval()) if ge else '?'
o['g_victory_dj']= 'Victory' in t
o['g_fist_normal']= 'Closed_Fist' in t
o['g_thumbup_normal']= 'Thumb_Up' in t
o['g_next']= 'Pointing_Up' in t
o['g_prev']= 'ILoveYou' in t
o['mode_now']=op('/project1/zz_mode')['mode'].eval()
o['indicator']=op('/project1/zz_modetext').par.text.eval()
print('VAL'+json.dumps(o))
