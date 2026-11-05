import json
o={}
zh=op('/project1/zz_hands')
o['zh_chans']=[c.name for c in zh.chans()]
o['left_pinch_uses_Leftness']= 'Leftness' in zh.par.value0.expr
o['left_active_uses_Leftness']= 'Leftness' in zh.par.value1.expr
o['right_pinch_uses_Rightness']= 'Rightness' in zh.par.value2.expr
o['right_active_uses_Rightness']= 'Rightness' in zh.par.value3.expr
o['speed_uses_left']= ('left_active' in op('/project1/zz_speed_ctrl').par.value0.expr) and ('left_pinch' in op('/project1/zz_speed_ctrl').par.value0.expr)
o['kanye_speed_uses_left']= 'left' in op('/project1/zz_audiotest').par.speed.expr
o['freq_uses_right']= ('right_active' in op('/project1/zz_filter').par.cutofffrequency.expr) and ('right_pinch' in op('/project1/zz_filter').par.cutofffrequency.expr)
o['freq_no_raw_h2slot']= ("['h2:" not in op('/project1/zz_filter').par.cutofffrequency.expr)
print('VAL'+json.dumps(o))
