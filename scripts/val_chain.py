import json
def rms(p):
    x=op(p); a=x.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else -1
o={}
o['src_sw_in']=[c.path.split('/project1/')[-1] for c in op('/project1/zz_src_sw').inputs]
o['filter_in']=[c.path.split('/project1/')[-1] for c in op('/project1/zz_filter').inputs]
o['eq_in']=[c.path.split('/project1/')[-1] for c in op('/project1/zz_eq').inputs]
o['dist_in']=[c.path.split('/project1/')[-1] for c in op('/project1/zz_dist').inputs]
o['out_in']=[c.path.split('/project1/')[-1] for c in op('/project1/zz_audioout').inputs]
o['in_warn']=op('/project1/zz_spotify_in').warnings()[:30]
o['out_warn']=op('/project1/zz_audioout').warnings()[:30]
o['out_device']=op('/project1/zz_audioout').par.device.eval()[:40]
o['rms_filter']=rms('/project1/zz_filter')
o['rms_eq']=rms('/project1/zz_eq')
o['rms_dist']=rms('/project1/zz_dist')
o['dist_flag']=op('/project1/zz_fx')['dist'].eval()
o['eq_bands_1_8_16']=[round(op('/project1/zz_eq').par['band%d'%i].eval(),1) for i in [1,8,16]]
print('VAL'+json.dumps(o))
