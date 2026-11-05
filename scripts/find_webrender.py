import td, json
out={}
mp=op('/project1/MediaPipe')
# achar webrender ops
wrs=[]
for c in mp.findChildren(type=None, maxDepth=4):
    t=c.type.lower()
    if 'webrender' in t or 'webbrowser' in t or t=='web':
        wrs.append((c.path.split('/project1/MediaPipe/')[-1], c.type))
out['web_ops']=wrs[:10]
# params do webrender1 (reload? url?)
wr=op('/project1/MediaPipe/webBrowser1/webrender1')
if wr:
    out['wr_pars']=[pg.name for pg in wr.pars() if any(k in pg.name.lower() for k in ['reload','url','address','active','play','reset','fps'])]
    try: out['wr_url']=wr.par.url.eval()[:80] if hasattr(wr.par,'url') else (wr.par.address.eval()[:80] if hasattr(wr.par,'address') else '?')
    except Exception: pass
print('FW'+json.dumps(out))
