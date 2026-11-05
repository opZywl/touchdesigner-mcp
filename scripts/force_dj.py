import td, json
out={}
p1=op('/project1')
# forca DJ
op('/project1/zz_mode').par.value0=1
out['mode']=op('/project1/zz_mode')['mode'].eval()
# recorders frescos
for nm,src in [('zz_rec_hands','/project1/null2'),('zz_rec_ctrl','/project1/null8')]:
    o=op('/project1/'+nm)
    if o: o.destroy()
    r=p1.create(td.trailCHOP,nm); r.nodeX=-200; r.nodeY=-900
    r.inputConnectors[0].connect(op(src))
    try: r.par.wlength=45; r.par.wlengthunit='seconds'
    except Exception: pass
# checagem live MediaPipe agora
h=op('/project1/MediaPipe/hands')
try:
    j=json.loads(h.text); gr=j.get('gestureResults',{})
    out['landmarks_now']=len(gr.get('landmarks',[]))
    out['resolution']=j.get('resolution',{})
except Exception as e: out['hands_err']=repr(e)[:80]
out['mp_allowcook']=op('/project1/MediaPipe').allowCooking
out['mp_reset_exists']=hasattr(op('/project1/MediaPipe').par,'Reset')
print('FD'+json.dumps(out))
