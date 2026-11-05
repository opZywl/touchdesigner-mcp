import td, json
out={}
p1=op('/project1')
zt=op('/project1/zz_audiotest'); zt.par.play=True
tmp=op('/project1/zz_tmp_out')
if not tmp:
    tmp=p1.create(td.audiodeviceoutCHOP,'zz_tmp_out'); tmp.nodeX=200; tmp.nodeY=-300
tmp.inputConnectors[0].connect(zt)
cab=None
for lbl in tmp.par.device.menuLabels:
    if 'CABLE Input' in lbl or ('VB-Audio' in lbl and 'CABLE Output' not in lbl):
        cab=lbl; break
if cab: tmp.par.device=cab
tmp.par.active=True
out['tmp_out_device']=tmp.par.device.eval()
out['out_dev_menu']=[l for l in tmp.par.device.menuLabels if 'CABLE' in l or 'VB' in l]
out['file_playing']=str(zt.par.play.eval())
print('CL'+json.dumps(out))
