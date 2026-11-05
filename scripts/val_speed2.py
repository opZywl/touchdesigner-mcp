import json
o={}
sc=op('/project1/zz_speed_ctrl')
o['speed_nohands']=round(sc['speed'].eval(),3)
o['freq_nohands']=round(op('/project1/zz_filter').par.cutofffrequency.eval(),0)
o['vol_nohands']=round(op('/project1/zz_audioout').par.volume.eval(),3)
e=sc.par.value0.expr
o['centered_0p08']= '0.08' in e
o['mode_gated']= 'zz_mode' in e
o['dj_range_2x']= '2.0 **' in e
print('VAL'+json.dumps(o))
