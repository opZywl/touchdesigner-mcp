import json
out = {}
def safe(fn, d='?'):
    try: return fn()
    except Exception as e: return 'ERR:'+repr(e)

mp = op('/project1/MediaPipe')
out['MediaPipe.allowCooking'] = safe(lambda: mp.allowCooking)
out['MediaPipe.cookState'] = safe(lambda: (mp.cooking, mp.cpuCookTime))

# the raw hands DAT (JSON landmarks)
for dpath in ['/project1/MediaPipe/hands','/project1/hand_tracking/gestures',
              '/project1/hand_tracking/normalized_data','/project1/hand_tracking/instance_data']:
    d = op(dpath)
    if d:
        out['DAT:'+dpath.split('/')[-1]] = safe(lambda d=d: ('rows='+str(d.numRows)+' txtlen='+str(len(d.text)) if hasattr(d,'numRows') else 'noRows'))

# what feeds /project1/null2 (-> midline)
n2 = op('/project1/null2')
if n2:
    out['null2_inputs'] = safe(lambda: [(c.path if c else None) for c in n2.inputs])
    out['null2_chans'] = safe(lambda: [(c.name, round(c.eval(),4)) for c in n2.chans()][:25])

# Hand_1 / Hand_2 base output
for hp in ['/project1/Hand_1','/project1/Hand_2']:
    h = op(hp)
    if h:
        out['HAND:'+hp.split('/')[-1]] = safe(lambda h=h: [(c.name, c.type) for c in h.children][:15])

# allowCooking of hand_tracking container
ht = op('/project1/hand_tracking')
out['hand_tracking.allowCooking'] = safe(lambda: ht.allowCooking)

# count WebRender / check video TOP cooking
vid = op('/project1/MediaPipe/video')
out['video_TOP'] = safe(lambda: (vid.width, vid.height) if vid else 'MISSING')

print('DIAG'+json.dumps(out))
