import json
out = {}

# codigo do motor varispeed (vai no DAT de callbacks do Script CHOP)
CODE = "\n".join([
"import numpy as np",
"_S = {}",
"BUF_SECS = 16.0",
"PRIME_S = 1.0",
"",
"def onCook(scriptOp):",
"    global _S",
"    scriptOp.clear()",
"    if not scriptOp.inputs:",
"        return",
"    inp = scriptOp.inputs[0]",
"    a = inp.numpyArray()",
"    if a is None or a.shape[1] == 0:",
"        return",
"    n = a.shape[1]",
"    rate = inp.rate or 44100.0",
"    try:",
"        scriptOp.rate = rate",
"    except Exception:",
"        pass",
"    mono = a[0].astype('float32')",
"    bufN = int(BUF_SECS * rate)",
"    if 'buf' not in _S or len(_S['buf']) != bufN:",
"        _S = {'buf': np.zeros(bufN, dtype='float32'), 'w': 0, 'r': 0.0, 'primed': False, 'tot': 0}",
"    buf = _S['buf']; w = _S['w']; r = _S['r']",
"    # escreve a entrada no ring buffer",
"    ix = (np.arange(n) + w) % bufN",
"    buf[ix] = mono",
"    w = (w + n) % bufN",
"    # velocidade (controle externo, default 1.0)",
"    sp = 1.0",
"    c = op('zz_speed_ctrl')",
"    if c is not None and c.numChans:",
"        try: sp = float(c[0].eval())",
"        except Exception: sp = 1.0",
"    if sp < 0.25: sp = 0.25",
"    if sp > 2.0: sp = 2.0",
"    # prime: espera encher PRIME_S antes de tocar",
"    if not _S['primed']:",
"        _S['tot'] = _S.get('tot', 0) + n",
"        if _S['tot'] < int(PRIME_S * rate):",
"            scriptOp.copyNumpyArray(np.zeros((1, n), dtype='float32'))",
"            _S['w'] = w; _S['r'] = r; return",
"        _S['primed'] = True",
"        r = float((w - int(PRIME_S * rate)) % bufN)",
"    # leitura em velocidade sp com interpolacao linear",
"    pos = r + sp * np.arange(n)",
"    base = np.floor(pos).astype(np.int64)",
"    frac = (pos - base).astype('float32')",
"    i0 = base % bufN; i1 = (base + 1) % bufN",
"    outv = buf[i0] * (1.0 - frac) + buf[i1] * frac",
"    r = r + sp * n",
"    # mantem a leitura numa janela segura atras da escrita",
"    behind = (w - (r % bufN)) % bufN",
"    lo = int(0.2 * rate); hi = bufN - int(1.0 * rate)",
"    if behind < lo:",
"        r -= (lo - behind)",
"    elif behind > hi:",
"        r += (behind - hi)",
"    r = r % bufN",
"    scriptOp.copyNumpyArray(outv.reshape(1, -1).astype('float32'))",
"    _S['w'] = w; _S['r'] = r",
])

cb = op('/project1/zz_vs_callbacks')
cb.text = CODE

# rewire: zz_spotify_in -> zz_vs -> zz_filter(lpf) -> zz_audioout
vs = op('/project1/zz_vs')
vs.inputConnectors[0].connect(op('/project1/zz_spotify_in'))
lpf = op('/project1/zz_filter')
lpf.inputConnectors[0].connect(vs)

def rms(o):
    try:
        a=o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else None
    except Exception as e: return 'ERR:'+repr(e)[:30]
out['in_rms'] = rms(op('/project1/zz_spotify_in'))
out['vs_rms'] = rms(vs)
out['vs_samples'] = vs.numSamples
out['vs_rate'] = vs.rate
out['vs_errors'] = [str(e)[:80] for e in (vs.errors(recurse=False) if hasattr(vs,'errors') else [])][:3]
out['lpf_in'] = [c.path.split('/project1/')[-1] for c in lpf.inputs]
print('VV'+json.dumps(out))
