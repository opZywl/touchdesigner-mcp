# Diagnostico do componente MediaPipe (fonte de video / webcam). Roda via Textport.
_LOG = 'C:/Users/lucas/WebstormProjects/touchdesigner-mcp/scripts/diag_mp.log'
_lines = []


def L(m):
    _lines.append(str(m))
    try:
        print('[MP]', m)
    except Exception:
        pass


try:
    mp = op('/project1/MediaPipe')
    L('MediaPipe: ' + (mp.path if mp else 'None'))
    if mp is not None:
        L('--- custom pars ---')
        try:
            for p in mp.customPars:
                try:
                    v = p.eval()
                except Exception as e:
                    v = 'EVAL_ERR ' + repr(e)
                L('  ' + p.name + ' [' + p.style + '] = ' + str(v))
        except Exception as e:
            L('  customPars erro: ' + repr(e))

        L('--- erros do componente ---')
        try:
            L(mp.errors(recurse=True) or 'nenhum')
        except Exception as e:
            L('errors() erro: ' + repr(e))

        L('--- Video Device In TOPs ---')
        try:
            vdi = [c for c in mp.findChildren(depth=15)
                   if getattr(c, 'isTOP', False) and 'videodevice' in c.type.lower()]
            L('encontrados: ' + str([v.path for v in vdi]))
            for v in vdi:
                try:
                    d = v.par.device
                    L(v.path + ' device=' + repr(d.eval()))
                    L('   menuNames=' + str(d.menuNames))
                    L('   menuLabels=' + str(d.menuLabels))
                except Exception as e:
                    L(v.path + ' device erro: ' + repr(e))
                try:
                    L('   errors: ' + (v.errors() or 'nenhum'))
                except Exception:
                    pass
        except Exception as e:
            L('busca VDI erro: ' + repr(e))

        # tambem procurar qualquer TOP com 'webcam'/'cam' no nome no projeto inteiro
        L('--- TOPs de captura no projeto ---')
        try:
            caps = [c for c in op('/project1').findChildren(depth=20)
                    if getattr(c, 'isTOP', False) and c.type.lower() in ('videodevicein', 'ndiin')]
            L(str([c.path + ':' + c.type for c in caps]))
        except Exception as e:
            L('busca caps erro: ' + repr(e))
except Exception as e:
    L('EXC: ' + repr(e))
finally:
    try:
        with open(_LOG, 'w') as f:
            f.write('\n'.join(_lines))
    except Exception:
        pass
