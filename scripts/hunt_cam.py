import json
out={'dats':[], 'storage':[], 'pars':[]}
mp=op('/project1/MediaPipe')
for c in mp.findChildren(type=None, maxDepth=5):
    # DAT text
    if hasattr(c,'text'):
        try:
            t=c.text
            if 'FaceTime' in t or '3A71' in t:
                out['dats'].append(c.path.split('/project1/MediaPipe/')[-1])
        except Exception: pass
    # storage
    try:
        st=c.storage
        if st:
            for k,v in st.items():
                if 'FaceTime' in str(v) or '3A71' in str(v):
                    out['storage'].append((c.path.split('/project1/MediaPipe/')[-1], k, str(v)[:40]))
    except Exception: pass
    # params com FaceTime
    try:
        for pg in c.pars():
            try:
                v=pg.eval()
                if isinstance(v,str) and ('FaceTime' in v or '3A71' in v):
                    out['pars'].append((c.path.split('/project1/MediaPipe/')[-1], pg.name, v[:40]))
            except Exception: pass
    except Exception: pass
# storage do proprio MediaPipe
try:
    for k,v in (mp.storage or {}).items():
        if 'FaceTime' in str(v) or '3A71' in str(v):
            out['storage'].append(('MediaPipe', k, str(v)[:40]))
except Exception: pass
print('HC'+json.dumps(out))
