import td, json
out={}
p1=op('/project1')
# device menu do audio in
adi=op('/project1/zz_probe_in')
if adi: adi.destroy()
adi=p1.create(td.audiodeviceinCHOP,'zz_probe_in'); adi.nodeX=-700; adi.nodeY=-600
try: out['in_devices']=list(adi.par.device.menuLabels)
except Exception as e: out['in_devices']='ERR:'+repr(e)
adi.destroy()
# zz operators presentes (versao salva)
out['zz_present']={nm: bool(op('/project1/'+nm)) for nm in ['zz_audiotest','zz_filter','zz_audioout','zz_mode','zz_modetext','zz_hud','zz_cam','zz_mix','win_fullscreen']}
# mediapipe ok?
out['mp_children']=len(op('/project1/MediaPipe').children) if op('/project1/MediaPipe') else 0
print('CC'+json.dumps(out))
