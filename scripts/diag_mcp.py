# Diagnostico DENTRO do TouchDesigner. Lista WebServer DATs, estado do
# componente MCP e testa o import dos modulos. Escreve log em disco.

_LOG = 'C:/Users/lucas/WebstormProjects/touchdesigner-mcp/scripts/diag_mcp.log'
_MODULES = 'C:/Users/lucas/td-mcp/extracted/modules'
_lines = []


def L(m):
    _lines.append(str(m))
    try:
        print('[DIAG]', m)
    except Exception:
        pass


try:
    L('=== DIAG START ===')
    root = op('/')
    allk = root.findChildren(depth=40)
    L('total ops no projeto: ' + str(len(allk)))

    ws = [c for c in allk if getattr(c, 'isDAT', False) and 'web' in c.type.lower()]
    L('--- WebServer DATs (' + str(len(ws)) + ') ---')
    for w in ws:
        info = {'path': w.path, 'type': w.type}
        for pn in ['active', 'port', 'reload', 'restart']:
            if hasattr(w.par, pn):
                try:
                    info[pn] = getattr(w.par, pn).eval()
                except Exception as e:
                    info[pn] = 'err:' + repr(e)
        L(str(info))

    comp = op('/project1/mcp_webserver_base')
    L('--- componente MCP ---')
    L('comp: ' + (comp.path if comp else 'None'))
    if comp is not None:
        if hasattr(comp.par, 'externaltox'):
            L('externaltox = ' + str(comp.par.externaltox.eval()))
        kids = comp.findChildren(depth=20)
        L('filhos (' + str(len(kids)) + '): ' + str([k.name + ':' + k.type for k in kids]))
        scr = comp.op('mcp_webserver_script')
        L('script DAT: ' + (scr.path if scr else 'None'))
        if scr is not None:
            try:
                L('  script errors: ' + (scr.errors() or 'nenhum'))
            except Exception as e:
                L('  script errors() falhou: ' + repr(e))

    import sys
    for p in [_MODULES, _MODULES + '/td_server']:
        if p not in sys.path:
            sys.path.append(p)
    L('mcp em sys.modules? ' + str('mcp' in sys.modules))
    try:
        if 'mcp' in sys.modules:
            del sys.modules['mcp']
        import mcp as _mcp
        L('import mcp OK -> ' + str(getattr(_mcp, '__file__', _mcp)))
    except Exception as e:
        L('import mcp ERRO: ' + repr(e))

    L('=== DIAG END ===')
except Exception as e:
    L('EXC: ' + repr(e))
finally:
    try:
        with open(_LOG, 'w') as f:
            f.write('\n'.join(_lines))
    except Exception:
        pass
