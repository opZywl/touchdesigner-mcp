import json
out = {}
def safe(fn, d='?'):
    try: return fn()
    except Exception as e: return 'ERR:'+repr(e)

# tabela de gestos conhecidos
for p in ['/project1/hand_tracking/known_gestures','/project1/hand_tracking/known_gestures1']:
    d = op(p)
    if d:
        out['TBL:'+p.split('/')[-1]] = safe(lambda d=d: d.text[:400])

# DATs de gesto (plumbing)
for p in ['/project1/hand_tracking/gestures','/project1/hand_tracking/json_gestures1',
          '/project1/hand_tracking/json_gestures2','/project1/hand_tracking/json_gestures']:
    d = op(p)
    if d:
        out['DAT:'+p.split('/')[-1]] = safe(lambda d=d: {'rows':getattr(d,'numRows','?'),'text':d.text[:300]})

# raw hands DAT gestures field
h = op('/project1/MediaPipe/hands')
if h:
    out['hands_gestures_field'] = safe(lambda: json.loads(h.text).get('gestureResults',{}).get('gestures', 'none'))

# existe algum CHOP de gesto?
ht = op('/project1/hand_tracking')
if ht:
    out['gesture_chops'] = safe(lambda: [c.path.split('hand_tracking/')[-1] for c in ht.findChildren(type=None, maxDepth=2) if 'gest' in c.name.lower()][:20])

print('GES'+json.dumps(out))
