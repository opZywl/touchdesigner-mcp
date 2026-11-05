# Corrige o componente MCP: seta o parametro externaltox (que estava vazio)
# pro caminho oficial e recarrega a rede, pra os modulos resolverem.

_LOG = 'C:/Users/lucas/WebstormProjects/touchdesigner-mcp/scripts/fix_mcp.log'
_TOX = 'C:/Users/lucas/td-mcp/extracted/mcp_webserver_base.tox'
_lines = []


def L(m):
    _lines.append(str(m))
    try:
        print('[FIX]', m)
    except Exception:
        pass


try:
    L('=== FIX START ===')
    comp = op('/project1/mcp_webserver_base')
    L('comp: ' + (comp.path if comp else 'None'))
    if comp is not None:
        rel = [p.name for p in comp.pars()
               if any(k in p.name.lower() for k in ['tox', 'reinit', 'reload', 'init'])]
        L('pars relevantes: ' + str(rel))

        try:
            comp.par.externaltox = _TOX
            L('externaltox setado -> ' + str(comp.par.externaltox.eval()))
        except Exception as e:
            L('set externaltox ERRO: ' + repr(e))

        for pn in ['reinitnet', 'reloadtox', 'reload', 'reinitextensions']:
            if hasattr(comp.par, pn):
                try:
                    comp.par[pn].pulse()
                    L('pulse ' + pn + ' OK')
                except Exception as e:
                    L('pulse ' + pn + ' ERRO: ' + repr(e))

        # reativa qualquer WebServer DAT apos o reload
        ws = [c for c in comp.findChildren(depth=20)
              if getattr(c, 'isDAT', False) and 'web' in c.type.lower()]
        L('WebServer DATs: ' + str([w.path for w in ws]))
        for w in ws:
            try:
                w.par.active = False
                w.cook(force=True)
                w.par.active = True
                w.cook(force=True)
                L('  reativado ' + w.path)
            except Exception as e:
                L('  reativar ERRO: ' + repr(e))

        scr = comp.op('mcp_webserver_script')
        if scr is not None:
            try:
                L('script errors: ' + (scr.errors() or 'nenhum'))
            except Exception as e:
                L('errors() ERRO: ' + repr(e))

    L('=== FIX END ===')
except Exception as e:
    L('EXC: ' + repr(e))
finally:
    try:
        with open(_LOG, 'w') as f:
            f.write('\n'.join(_lines))
    except Exception:
        pass
