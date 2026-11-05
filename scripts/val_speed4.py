import json
o={}
f=op('/project1/zz_filter').par.cutofffrequency
v=op('/project1/zz_audioout').par.volume
o['freq_mode']=f.mode.name
o['vol_mode']=v.mode.name
o['freq_expr']=(f.expr if f.mode.name=='EXPRESSION' else None)
o['vol_expr']=(v.expr if v.mode.name=='EXPRESSION' else None)
o['left_active']=round(op('/project1/zz_hands')['left_active'].eval(),3)
o['mode']=round(op('/project1/zz_mode')['mode'].eval(),3)
print('VAL'+json.dumps(o))
