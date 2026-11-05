# Fase A (via Textport): para o loop do MediaPipe (libera CPU) e conserta o
# componente MCP (externaltox correto). Depois disso o exec HTTP fica confiavel.
_LOG = 'C:/Users/lucas/WebstormProjects/touchdesigner-mcp/scripts/stabilize.log'
_TOX = 'C:/Users/lucas/td-mcp/extracted/mcp_webserver_base.tox'
_lines = []


def L(m):
    _lines.append(str(m))
    try:
        print('[STAB]', m)
    except Exception:
        pass


try:
    L('=== STABILIZE START ===')

    # 1) parar o MediaPipe (mata o loop de erro de webcam)
    mp = op('/project1/MediaPipe')
    if mp is not None:
        try:
            mp.allowCooking = False
            L('MediaPipe.allowCooking=False OK')
        except Exception as e:
            L('parar MediaPipe erro: ' + repr(e))
    else:
        L('MediaPipe nao encontrado')

    # 2) consertar o componente MCP
    parent = op('/project1') or op('/')
    old = parent.op('mcp_webserver_base')
    if old is not None:
        try:
            old.destroy()
            L('MCP antigo removido')
        except Exception as e:
            L('destroy erro: ' + repr(e))
    comp = parent.loadTox(_TOX)
    L('MCP recriado: ' + (comp.path if comp else 'None'))
    if comp is not None:
        try:
            comp.par.externaltox = _TOX
            L('externaltox -> ' + str(comp.par.externaltox.eval()))
        except Exception as e:
            L('set externaltox erro: ' + repr(e))
        for pn in ['reinitnet', 'reinitextensions']:
            if hasattr(comp.par, pn):
                try:
                    comp.par[pn].pulse()
                    L('pulse ' + pn)
                except Exception as e:
                    L('pulse ' + pn + ' erro: ' + repr(e))

    L('=== STABILIZE END ===')
except Exception as e:
    L('EXC: ' + repr(e))
finally:
    try:
        with open(_LOG, 'w') as f:
            f.write('\n'.join(_lines))
    except Exception:
        pass
