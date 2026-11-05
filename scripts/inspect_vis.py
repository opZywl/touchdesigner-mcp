import json
out={}
asp=op('/project1/audiospect1')
out['audiospect_in']=[c.path.split('/project1/')[-1] for c in asp.inputs]
out['audiospect_chans']=asp.numChans
out['audiospect_samples']=asp.numSamples
out['audiospect_scope']=asp.par.scope.eval() if hasattr(asp.par,'scope') else '?'
# o que alimenta o visual (null9, render1)
for nm in ['null9','null8','null7','popto1','math50','resample1']:
    o=op('/project1/'+nm)
    if o:
        try: out['CHAN:'+nm]={'chans':o.numChans,'inputs':[c.path.split('/project1/')[-1] for c in o.inputs]}
        except Exception: pass
# render1 / geo instancing
r=op('/project1/render1')
out['render1_exists']=bool(r)
# resample1 input (provavelmente o audiospect -> bars)
rs=op('/project1/resample1')
if rs:
    out['resample1_in']=[c.path.split('/project1/')[-1] for c in rs.inputs]
    out['resample1_chans']=rs.numChans
print('IV'+json.dumps(out))
