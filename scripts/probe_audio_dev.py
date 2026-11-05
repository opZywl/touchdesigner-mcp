import td, json
out = {}
p1 = op('/project1')

# Audio Device In CHOP de teste
adi = op('/project1/zz_probe_adin')
if not adi:
    adi = p1.create(td.audiodevinCHOP, 'zz_probe_adin'); adi.nodeX=-600; adi.nodeY=-600

def menu(par):
    try:
        return list(zip(par.menuNames, par.menuLabels))
    except Exception:
        try: return list(par.menuLabels)
        except Exception as e: return 'ERR:'+repr(e)

# driver (WASAPI habilita loopback no TD)
out['in_driver_menu']  = safe = menu(adi.par.driver) if hasattr(adi.par,'driver') else 'no driver par'
out['in_driver_now']   = adi.par.driver.eval() if hasattr(adi.par,'driver') else '?'
# tem param de loopback?
out['in_has_loopback'] = hasattr(adi.par, 'loopback')
if hasattr(adi.par,'loopback'):
    out['in_loopback_now'] = str(adi.par.loopback.eval())
# lista de devices de entrada
out['in_device_menu'] = menu(adi.par.device) if hasattr(adi.par,'device') else 'no device par'

# Audio Device Out (saida) — devices
ado = op('/project1/zz_audioout')
if ado and hasattr(ado.par,'device'):
    out['out_device_menu'] = menu(ado.par.device)
    out['out_driver_menu'] = menu(ado.par.driver) if hasattr(ado.par,'driver') else '?'

# limpar probe
adi.destroy()
print('AD'+json.dumps(out))
