import json
o={}
asp=op('/project1/audiospect1')
o['audiospect_chans']=asp.numChans
o['audiospect_in']=[c.path.split('/project1/')[-1] for c in asp.inputs]
mono=op('/project1/zz_mono')
o['mono_chans']=mono.numChans if mono else -1
o['mono_in']=[c.path.split('/project1/')[-1] for c in mono.inputs] if mono else []
rs=op('/project1/resample1')
o['resample_chans']=rs.numChans if rs else -1
r=op('/project1/render1'); a=r.numpyArray()
o['render_mean']=round(float(a.mean()),4) if a is not None else -1
o['render_std']=round(float(a.std()),4) if a is not None else -1
print('VAL'+json.dumps(o))
