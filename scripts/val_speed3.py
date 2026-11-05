import json
o={}
sc=op('/project1/zz_speed_ctrl')
e=sc.par.value0.expr
o['expr']=e
# detect hands presence sources used by the speed chain
o['centered_0p08']= '0.08' in e
o['mode_gated']= 'zz_mode' in e
o['dj_range_2x']= '2.0 **' in e
# pull live hand-presence indicators if available
try:
    o['nhands']=op('/project1/zz_hands')['nhands'].eval()
except Exception as ex:
    o['nhands']='ERR:'+str(ex)
# read filter/vol defaults (static pars, not driven)
o['freq_par']=round(op('/project1/zz_filter').par.cutofffrequency.eval(),0)
o['vol_par']=round(op('/project1/zz_audioout').par.volume.eval(),3)
o['speed_live']=round(sc['speed'].eval(),3)
print('VAL'+json.dumps(o))
