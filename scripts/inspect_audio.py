import json
out = {}
def safe(fn):
    try: return fn()
    except Exception as e: return 'ERR:'+repr(e)

p1 = op('/project1')
out['project1_children'] = safe(lambda: [(c.name, c.type) for c in p1.children])

ht = op('/project1/hand_tracking')
if ht:
    out['hand_tracking_children'] = safe(lambda: [(c.name, c.type) for c in ht.children])
    out['hand_tracking_chops'] = safe(lambda: [c.path for c in ht.findChildren(type=CHOP)])

ctrl = op('/project1/COntrols')
if ctrl:
    out['controls_chans'] = safe(lambda: [(ch.name, round(ch.eval(),4)) for ch in ctrl.chans()])

out['audio_ops'] = safe(lambda: [(c.name, c.type) for c in p1.children if c.type in ('audiofileinCHOP','audiodevoutCHOP','audiospectCHOP') or 'audio' in c.name.lower()])
out['zz_ops'] = safe(lambda: [(c.name, c.type) for c in p1.children if c.name.startswith('zz_')])

result = 'JSONSTART'+json.dumps(out)+'JSONEND'
print(result)
