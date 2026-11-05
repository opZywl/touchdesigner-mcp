import json
out = {}

# 1) capturar em estereo
adi = op('/project1/zz_spotify_in')
fmt_opts = []
try: fmt_opts = list(adi.par.format.menuLabels)
except Exception: pass
try:
    adi.par.format = 'stereo'
    out['format_set'] = adi.par.format.eval()
except Exception as e:
    out['format_err'] = repr(e)[:60]
out['format_opts'] = fmt_opts

# 2) motor varispeed ESTEREO (2 canais) + clamp 0.3..3.0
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
"    nch = a.shape[0]; n = a.shape[1]",
"    rate = inp.rate or 44100.0",
"    try: scriptOp.rate = rate",
"    except Exception: pass",
"    bufN = int(BUF_SECS * rate)",
"    if 'buf' not in _S or _S['buf'].shape != (2, bufN):",
"        _S = {'buf': np.zeros((2, bufN), dtype='float32'), 'w': 0, 'r': 0.0, 'primed': False, 'tot': 0}",
"    buf = _S['buf']; w = _S['w']; r = _S['r']",
"    inL = a[0].astype('float32')",
"    inR = a[1].astype('float32') if nch >= 2 else inL",
"    ix = (np.arange(n) + w) % bufN",
"    buf[0, ix] = inL; buf[1, ix] = inR",
"    w = (w + n) % bufN",
"    sp = 1.0",
"    c = op('zz_speed_ctrl')",
"    if c is not None and c.numChans:",
"        try: sp = float(c[0].eval())",
"        except Exception: sp = 1.0",
"    if sp < 0.3: sp = 0.3",
"    if sp > 3.0: sp = 3.0",
"    if not _S['primed']:",
"        _S['tot'] = _S.get('tot', 0) + n",
"        if _S['tot'] < int(PRIME_S * rate):",
"            scriptOp.copyNumpyArray(np.zeros((2, n), dtype='float32'))",
"            _S['w'] = w; _S['r'] = r; return",
"        _S['primed'] = True",
"        r = float((w - int(PRIME_S * rate)) % bufN)",
"    pos = r + sp * np.arange(n)",
"    base = np.floor(pos).astype(np.int64)",
"    frac = (pos - base).astype('float32')",
"    i0 = base % bufN; i1 = (base + 1) % bufN",
"    outL = buf[0, i0] * (1.0 - frac) + buf[0, i1] * frac",
"    outR = buf[1, i0] * (1.0 - frac) + buf[1, i1] * frac",
"    r = r + sp * n",
"    behind = (w - (r % bufN)) % bufN",
"    lo = int(0.2 * rate); hi = bufN - int(1.0 * rate)",
"    if behind < lo: r -= (lo - behind)",
"    elif behind > hi: r += (behind - hi)",
"    r = r % bufN",
"    scriptOp.copyNumpyArray(np.stack([outL, outR]).astype('float32'))",
"    _S['w'] = w; _S['r'] = r",
])
op('/project1/zz_vs_callbacks').text = CODE
print('SE'+json.dumps(out))
