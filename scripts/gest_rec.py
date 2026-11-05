import td, json
out={}
# modo atual
out['mode_now']=op('/project1/zz_mode')['mode'].eval()
out['last_toggle']=op('/project1/zz_mode').fetch('last_toggle','nunca')
# trail nos gestos
old=op('/project1/zz_rec_gest')
if old: old.destroy()
rec=op('/project1').create(td.trailCHOP,'zz_rec_gest'); rec.nodeX=-200; rec.nodeY=-800
rec.inputConnectors[0].connect(op('/project1/hand_tracking/gestures'))
try: rec.par.wlength=60; rec.par.wlengthunit='seconds'
except Exception: pass
out['rec']=rec.path
out['gest_chans']=[c.name for c in rec.chans()][:16]
print('GR'+json.dumps(out))
