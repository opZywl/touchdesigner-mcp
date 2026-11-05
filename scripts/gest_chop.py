import json
out={}
g=op('/project1/hand_tracking/gestures')
if g:
    out['type']=g.type
    out['chans']=[(c.name, round(c.eval(),3)) for c in g.chans()]
    out['inputs']=[c.path for c in g.inputs]
# o que alimenta gestures? rastrear origem
for p in ['/project1/hand_tracking/select14','/project1/hand_tracking/reorder2','/project1/hand_tracking/pattern2']:
    o=op(p)
    if o and o.type.endswith(('CHOP','chop')) or (o and hasattr(o,'chans')):
        try: out['SRC:'+p.split('/')[-1]]=[(c.name, round(c.eval(),3)) for c in o.chans()][:10]
        except Exception: pass
print('GC'+json.dumps(out))
