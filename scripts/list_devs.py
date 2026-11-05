import td, json
out={}
p1=op('/project1')
# DAT que lista dispositivos
dd=op('/project1/zz_probe_devs')
if dd: dd.destroy()
dd=p1.create(td.audiodevicesDAT,'zz_probe_devs'); dd.nodeX=-600; dd.nodeY=-700
out['devices_table']=dd.text[:1500]
# Audio Device In: driver + loopback?
adi=op('/project1/zz_probe_adin2')
if adi: adi.destroy()
adi=p1.create(td.audiodeviceinCHOP,'zz_probe_adin2'); adi.nodeX=-600; adi.nodeY=-600
def menu(par):
    try: return list(par.menuLabels)
    except Exception as e: return 'ERR'
out['in_driver_menu']=menu(adi.par.driver) if hasattr(adi.par,'driver') else 'none'
out['in_has_loopback']=hasattr(adi.par,'loopback')
out['in_loopback_par']=[p for p in dir(adi.par) if 'loop' in p.lower()]
out['in_device_menu']=menu(adi.par.device) if hasattr(adi.par,'device') else 'none'
dd.destroy(); adi.destroy()
print('LD'+json.dumps(out))
