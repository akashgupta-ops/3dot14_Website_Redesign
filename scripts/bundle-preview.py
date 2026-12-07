# Packs one built page (default: home) into a single self-contained HTML file for sharing a preview.
import re, base64, sys
page = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
out = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/preview/index.html'
D = 'dist/'
b64 = lambda p: base64.b64encode(open(D + p.lstrip('/'), 'rb').read()).decode()
s = open(D + page).read()
def css(m):
    c = open(D + m.group(1).lstrip('/')).read()
    def font(fm):
        url, fmt = fm.group(1), fm.group(2)
        return f'url(data:font/woff2;base64,{b64(url)})format("{fmt}")' if 'newsreader-latin' in url else f'url(data:,)format("{fmt}")'
    c = re.sub(r'url\((/_astro/[^)]+\.woff2?)\)\s*format\("([^"]+)"\)', font, c)
    return f'<style>{c}</style>'
s = re.sub(r'<link rel="stylesheet" href="(/_astro/[^"]+\.css)">', css, s)
s = re.sub(r"await\s*\(\s*await fetch\(`?['\"]?/data/land\.bin['\"]?`?\)\s*\)\.arrayBuffer\(\)", f"Uint8Array.from(atob('{b64('/data/land.bin')}'),c=>c.charCodeAt(0)).buffer", s)
for f in set(re.findall(r'(/images/people/[^"\s]+\.webp)', s)):
    s = s.replace(f'"{f}"', f'"data:image/webp;base64,{b64(f)}"')
s = s.replace('href="/favicon.svg"', f'href="data:image/svg+xml;base64,{b64("/favicon.svg")}"')
s = re.sub(r'<title>[^<]*</title>', '<title>3dot14 Home Preview</title>', s, count=1)
open(out, 'w').write(s)
print('bundled', page, '->', out, len(s) // 1024, 'KB; leftover /_astro refs:', s.count('/_astro/'))
