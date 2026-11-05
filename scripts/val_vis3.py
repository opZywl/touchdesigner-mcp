import json
o={}
mono=op('/project1/zz_mono')
o['mono_in']=[c.path.split('/project1/')[-1] for c in mono.inputs]
o['mono_chans']=mono.numChans
o['audiospect_in']=[c.path.split('/project1/')[-1] for c in op('/project1/audiospect1').inputs]
o['audiospect_chans']=op('/project1/audiospect1').numChans
o['reads_postfilter']= ('zz_filter' in str([c.path for c in mono.inputs]))
def rms(p):
    x=op(p); a=x.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else -1
o['filter_rms']=rms('/project1/zz_filter')
print('VAL'+json.dumps(o))
