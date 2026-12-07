"""Insert or replace the shared Glass Orbit theme blocks in each page (idempotent).
Usage (from the repo root): python3 tools/site-build/inject_theme.py *.html"""
import sys, re, pathlib
tdir = pathlib.Path(__file__).parent
head = (tdir/'theme-head.html').read_text().strip()
body = (tdir/'theme-body.html').read_text().strip()
for p in map(pathlib.Path, sys.argv[1:]):
    h = p.read_text()
    hs, he = '<!-- glass-orbit theme: start', '<!-- glass-orbit theme: end -->'
    bs, be = '<!-- glass-orbit aura: start', '<!-- glass-orbit aura: end -->'
    if hs in h:
        h = h[:h.index(hs)] + head + h[h.index(he)+len(he):]
    else:
        assert h.count('</head>') == 1; h = h.replace('</head>', head + '\n</head>', 1)
    if bs in h:
        h = h[:h.index(bs)] + body + h[h.index(be)+len(be):]
    else:
        assert h.count('</body>') == 1; h = h.replace('</body>', body + '\n</body>', 1)
    p.write_text(h); print('ok', p.name)
