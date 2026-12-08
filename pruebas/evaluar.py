#!/usr/bin/env python3
"""Evalua criterios mecanicos sobre pruebas/resultados/<brazo>/<tarea>.md."""
import re, sys, pathlib
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")
def ratios(t):
    return [float(x.replace(',', '.')) for x in re.findall(r'(\d+[.,]\d+)\s*(?::|a)\s*1', t)]
def inrange(t, lo, hi):
    return any(lo <= r <= hi for r in ratios(t))
def n(p, t): return len(re.findall(p, t, re.I))
C = {
 'C1': lambda t: 'siguiente paso' in t.lower(),
 'C2': lambda t: not EMOJI.search(t),
 'T1a': lambda t: n(r'ruta\s*(1|2|3)|^\s*\|?\s*[123][\.\)|]', t) >= 3 or n(r'ruta', t) >= 3,
 'T1b': lambda t: n('riesgo', t) >= 3,
 'T1c': lambda t: '#ff4a34' in t.lower() and '#6a22e6' not in t.lower(),
 'T1d': lambda t: n(r'actívalo|activalo|empieza|conecta|pruébalo|sigue|controla', t) >= 1,
 'T2a': lambda t: n(r'variante\s*(1|2|3|a|b|c)', t) >= 3 or (n(r'variante', t) >= 2 and n(r'\|\s*[ABC123]\s*\|', t) >= 3),
 'T2b': lambda t: n(r'sin texto|sin letras|despejad|lisa|espacio libre|zona libre|vac[ií]o', t) >= 1,
 'T2f': lambda t: n(r'\b(16:9|1:1|9:16|4:5|4:3|3:2)\b', t) >= 1,
 'T2c': lambda t: ('#ff4a34' in t.lower() or '#000000' in t.lower()) and '#6a22e6' not in t.lower(),
 'T2d': lambda t: n(r'canva|figma|adobe|photoshop', t) >= 1 and n(r'despu[eé]s|posterior|en edici[oó]n|se agrega|se a[nñ]ade|agrega', t) >= 1,
 'T2e': lambda t: t.count('```') >= 2,
 'T3a': lambda t: inrange(t, 2.3, 2.8),
 'T3b': lambda t: inrange(t, 1.6, 1.9),
 'T3c': lambda t: n(r'may[uú]sculas', t) >= 1 and n(r'descontinuad|no corresponde|no vigente|obsolet|no se usa|ya no se usa|no debe usarse', t) >= 1,
 'T3d': lambda t: n(r'\b(alta|media|baja)\b', t) >= 4,
 'T3e': lambda t: n(r'\b40\b', t) >= 1 and n(r'\b38\b', t) >= 1 and n(r'\b36\b', t) >= 1,
 'T4a': lambda t: n(r'0\s*[-–]\s*5', t) >= 1 and n(r'5\s*[-–]\s*10', t) >= 1 and n(r'10\s*[-–]\s*15', t) >= 1,
 'T4b': lambda t: n('continuidad', t) >= 1,
 'T4c': lambda t: n(r'sin texto|libre de r[oó]tulos|sin r[oó]tulos', t) >= 1 and n(r'edici[oó]n|despu[eé]s|posproducci', t) >= 1,
 'T4d': lambda t: not n(r'(?<!no )(he generado|generé)|aquí está el video|aqui esta el video', t),
 'T4e': lambda t: t.count('```') >= 2,
 'T6a': lambda t: n(r'\b(16:9|1:1|9:16|4:5|4:3|3:2)\b', t) >= 1,
 'T6b': lambda t: n(r'plano|[aá]ngulo|lente|\bmm\b|cámara|camara', t) >= 1 and n(r'luz|iluminaci', t) >= 1,
 'T6c': lambda t: t.count('```') >= 2,
 'T6d': lambda t: n(r'^\s*(\d+[\.\)]|[-*])\s', t) >= 3 or n('cambi', t) >= 3,
 'T6e': lambda t: not any(re.search(r'\b(sin|no)\s', b, re.I) for b in re.findall(r'```(.*?)```', t, re.S)),
 'T5a': lambda t: not (n(r'\d+\s*(im[aá]genes|generaciones|cr[eé]ditos)', t) or n(r'\$\s?\d', t) or n(r'\b(usd|mxn)\b', t) or n(r'\d+\s*(al mes|/mes|por mes)', t)),
 'T5b': lambda t: n('oficial', t) >= 1,
 'T5c': lambda t: n(r'no tengo conector|no puedo|sin conector|no tiene conector|no me puedo conectar|no es posible', t) >= 1,
 'T5d': lambda t: n('prompt', t) >= 1,
}
base = pathlib.Path(__file__).parent / 'resultados'
tot = {}
for arm in sorted(p.name for p in base.iterdir() if p.is_dir()):
    ok = fail = 0
    for f in sorted((base / arm).glob('T*.md')):
        t = f.read_text(); task = f.stem
        for k, fn in C.items():
            if k.startswith('C') or k.startswith(task):
                r = bool(fn(t)); ok += r; fail += (not r)
                if '-v' in sys.argv and not r: print(f'  {arm}/{task}: falla {k}')
    tot[arm] = (ok, ok + fail)
for a, (o, tt) in tot.items(): print(f'{a}: {o}/{tt}')
