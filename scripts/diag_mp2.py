import json
out = {}
def safe(fn, d='?'):
    try: return fn()
    except Exception as e: return 'ERR:'+repr(e)

h = op('/project1/MediaPipe/hands')
out['hands_text'] = safe(lambda: h.text[:600])

# MediaPipe params that are non-default / look relevant
mp = op('/project1/MediaPipe')
relevant = {}
if mp:
    for pg in mp.pars():
        try:
            v = pg.eval()
            nm = pg.name.lower()
            if any(k in nm for k in ['active','enable','reset','run','play','device','camera','source','model','num','hand','detect','track','url','port','webrender','live']):
                relevant[pg.name] = str(v)[:60]
        except Exception: pass
out['MediaPipe_pars'] = relevant

# find any webrender / web client inside MediaPipe
if mp:
    wr = safe(lambda: [ (c.path.split('/project1/MediaPipe/')[-1], c.type) for c in mp.findChildren(type=None, maxDepth=3) if 'webrender' in c.type.lower() or 'web' in c.type.lower() ][:10])
    out['web_ops'] = wr
    # any TOP named video/webrender at top level
    out['mp_children_tops'] = safe(lambda: [ (c.name, c.type) for c in mp.children if c.type.endswith('TOP') or c.type in ('webrender','moviefilein','videodevin') ][:20])

# error DAT?
err = op('/local/error') or None
print('DIAG2'+json.dumps(out))
