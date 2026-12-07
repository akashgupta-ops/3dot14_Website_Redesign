"""Generate the new 3dot14 pages from the advertisers.html shell (header, footer, lead form, theme, shared JS).
Usage (from the repo root): python3 tools/site-build/gen_pages.py .
Content lives in pages_content.py (same folder). Copy is DRAFT: marked in an HTML comment on every page."""
import sys, re, html, pathlib, importlib.util
repo = pathlib.Path(sys.argv[1])
here = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location('pc', here / 'pages_content.py'); pc = importlib.util.module_from_spec(spec); spec.loader.exec_module(pc)
sys.path.insert(0, str(here)); from linkmap import wire

src = (repo / 'advertisers.html').read_text()
head_end = src.index('<main>')
shell_head = src[:head_end]
cta_start = src.index('<section style="padding:40px 0 112px" id="start">')
cta_end = src.index('</section>', cta_start) + len('</section>')
cta_tpl = src[cta_start:cta_end]
tail = src[src.index('</main>'):]
# shared script: keep everything before the advertisers-specific part
js_cut = tail.index('/* ===================== ADVERTISERS PAGE ===================== */')
js_end = tail.index('</script>', js_cut)
tail_pre, tail_post = tail[:js_cut], tail[js_end:]
shell_head = shell_head.replace(' aria-current="page"', '')

ICONS = {
 'screen':'<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
 'target':'<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r=".8"/>',
 'sliders':'<path d="M4 7h16M4 12h16M4 17h10"/><circle cx="18" cy="17" r="2"/>',
 'layout':'<rect x="3" y="4" width="8" height="7" rx="1.5"/><rect x="13" y="4" width="8" height="16" rx="1.5"/><rect x="3" y="13" width="8" height="7" rx="1.5"/>',
 'trend':'<path d="M4 19 9.5 12l3.5 3.5L20 6"/><path d="M15 6h5v5"/>',
 'bars':'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 'users':'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.6 3.4-5.5 6.5-5.5s5.7 1.9 6.5 5.5"/><circle cx="17" cy="9" r="2.5"/><path d="M17 14c2.3.2 3.9 1.8 4.5 4.5"/>',
 'shield':'<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6L12 3Z"/><path d="m9 12 2 2 4-4"/>',
 'spark':'<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M18 6l-2.5 2.5M8.5 15.5 6 18"/>',
 'globe':'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3Z"/>',
 'cpu':'<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/><path d="M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/>',
 'brush':'<path d="M14.5 4.5 19.5 9.5 11 18l-5 1 1-5 7.5-9.5Z"/><path d="M13 6l5 5"/>',
 'gamepad':'<path d="M7 8h10a4 4 0 0 1 4 4v1a3 3 0 0 1-5.3 1.9L14.5 13.5h-5l-1.2 1.4A3 3 0 0 1 3 13v-1a4 4 0 0 1 4-4Z"/><path d="M8 10.5v3M6.5 12h3"/><circle cx="16" cy="11" r=".8"/><circle cx="17.5" cy="13" r=".8"/>',
 'coin':'<circle cx="12" cy="12" r="8"/><path d="M14.5 9.2c-.6-.8-1.5-1.2-2.6-1.2-1.6 0-2.7.8-2.7 2s1.1 1.7 2.8 2c1.7.3 2.8.8 2.8 2.1 0 1.2-1.2 2-2.8 2-1.2 0-2.2-.5-2.8-1.3M12 6.5v11"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6 8.5-6"/>',
 'book':'<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5v-15Z"/><path d="M4 20.5A2.5 2.5 0 0 1 6.5 18H20v3H6.5"/>',
 'gift':'<rect x="3.5" y="9" width="17" height="11" rx="1.5"/><path d="M2.5 9h19M12 9v11M12 9c-1.5-3.5-5.5-4-5.5-1.5S10 9 12 9Zm0 0c1.5-3.5 5.5-4 5.5-1.5S14 9 12 9Z"/>',
 'flag':'<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 'pin':'<path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11Z"/><circle cx="12" cy="10" r="2.4"/>',
}
def icon(k): return f'<span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS.get(k, ICONS["spark"])}</svg></span>'
E = lambda s: s  # copy is trusted, written by us (may contain <em>)

def sec_cards(s, idx):
    items = ''.join(f'<article class="acard reveal"><span class="n">{i+1:02d}</span>{icon(ic)}<h3>{t}</h3><p>{p}</p></article>' for i,(t,p,ic) in enumerate(s['items']))
    cols = ' g2' if len(s['items']) in (2,4) else ''
    return f'<section class="asec"{sid(s)}><div class="ash reveal"><span class="ey">{s["ey"]}</span><h2>{s["h2"]}</h2>{p_(s)}</div><div class="agrid{cols}">{items}</div></section>'
def sec_steps(s, idx):
    items = ''.join(f'<li class="gstep reveal"><span class="n">{i+1:02d}</span><b>{t}</b><small>{p}</small></li>' for i,(t,p) in enumerate(s['items']))
    return f'<section class="asec"{sid(s)}><div class="ash reveal"><span class="ey">{s["ey"]}</span><h2>{s["h2"]}</h2>{p_(s)}</div><ol class="gsteps">{items}</ol></section>'
def sec_stats(s, idx):
    items = ''.join(f'<div class="gstat reveal"><b>{n}</b><span>{l}</span></div>' for n,l in s['items'])
    note = f'<p class="gnote">{s["note"]}</p>' if s.get('note') else ''
    return f'<section class="asec"{sid(s)}><div class="ash reveal"><span class="ey">{s["ey"]}</span><h2>{s["h2"]}</h2>{p_(s)}</div><div class="gstats">{items}</div>{note}</section>'
def sec_faq(s, idx):
    items = ''.join(f'<details class="gfaq reveal"><summary>{q}<i aria-hidden="true"></i></summary><p>{a}</p></details>' for q,a in s['items'])
    return f'<section class="asec"{sid(s)}><div class="ash reveal"><span class="ey">{s["ey"]}</span><h2>{s["h2"]}</h2>{p_(s)}</div><div class="gfaqs">{items}</div></section>'
def sec_list(s, idx):
    """rows: (title, meta, text, link_label, href) — used for roles, posts, case studies, offers"""
    rows = ''
    for r in s['items']:
        t, meta, txt = r[0], r[1], r[2]
        link = f'<a class="glink" href="{r[4]}">{r[3]} <span aria-hidden="true">→</span></a>' if len(r) > 4 and r[4] else ''
        rid = f' id="{r[5]}"' if len(r) > 5 else ''
        rows += f'<article class="grow reveal"{rid}><div class="gmeta mono">{meta}</div><div class="gbody"><h3>{t}</h3><p>{txt}</p>{link}</div></article>'
    return f'<section class="asec"{sid(s)}><div class="ash reveal"><span class="ey">{s["ey"]}</span><h2>{s["h2"]}</h2>{p_(s)}</div><div class="grows">{rows}</div></section>'
def sec_terms(s, idx):
    letters = sorted({t[0][0].upper() for t in s['items']})
    nav = '<nav class="gaz" aria-label="Jump to letter">' + ''.join(f'<a href="#g-{l}">{l}</a>' for l in letters) + '</nav>'
    body = ''
    for l in letters:
        body += f'<div class="gletter" id="g-{l}"><span class="gl">{l}</span><dl>' + ''.join(f'<dt>{t}</dt><dd>{d}</dd>' for t,d in sorted(s['items']) if t[0].upper()==l) + '</dl></div>'
    return f'<section class="asec"{sid(s)}><div class="ash reveal"><span class="ey">{s["ey"]}</span><h2>{s["h2"]}</h2>{p_(s)}</div>{nav}<div class="gterms">{body}</div></section>'
def sec_prose(s, idx):
    body = ''.join(f'<h3 id="s{i+1}">{h}</h3>' + ''.join(f'<p>{p}</p>' for p in ps) for i,(h,ps) in enumerate(s['items']))
    toc = '<ol class="gtoc">' + ''.join(f'<li><a href="#s{i+1}">{h}</a></li>' for i,(h,_) in enumerate(s['items'])) + '</ol>'
    note = f'<p class="gdraft">{s["note"]}</p>' if s.get('note') else ''
    return f'<section class="asec gprose-sec"{sid(s)}><div class="gprose-grid"><aside class="gaside"><span class="mono">Contents</span>{toc}</aside><div class="gprose">{note}{body}</div></div></section>'
def sec_contact(s, idx):
    cards = ''.join(f'<article class="acard reveal"><span class="n">{i+1:02d}</span>{icon(ic)}<h3>{t}</h3><p>{p}</p>{a}</article>' for i,(t,p,ic,a) in enumerate(s['items']))
    return f'<section class="asec"{sid(s)}><div class="ash reveal"><span class="ey">{s["ey"]}</span><h2>{s["h2"]}</h2>{p_(s)}</div><div class="agrid">{cards}</div></section>'
def sid(s): return f' id="{s["id"]}"' if s.get('id') else ''
def p_(s): return f'<p>{s["p"]}</p>' if s.get('p') else ''
SECS = dict(cards=sec_cards, steps=sec_steps, stats=sec_stats, faq=sec_faq, list=sec_list, terms=sec_terms, prose=sec_prose, contact=sec_contact)

def hero(pg):
    w = pg.get('widget')
    crumb = f'<div class="mono"><b>{pg["crumb"][0]}</b> &nbsp; {pg["crumb"][1]}</div>'
    ctas = f'<div style="display:flex;gap:12px;flex-wrap:wrap"><a href="#start" class="btn btn-o" data-lead>{pg.get("cta","Talk to us")} <span class="ar">→</span></a>'
    if pg.get('cta2'): ctas += f'<a href="{pg["cta2"][1]}" class="btn btn-g">{pg["cta2"][0]}</a>'
    ctas += '</div>'
    copy = f'<div class="copy">{crumb}<h1>{pg["h1"]}</h1><p class="lede">{pg["lede"]}</p>{ctas}</div>'
    if w:
        vis = (f'<div class="card reveal" role="region" aria-label="{html.escape(w["title"])}"><div class="ctop"><span class="t"><i></i>{w["title"]}</span><span class="tag">{w.get("tag","click any node")}</span></div>'
               f'<div class="cv gflow" style="height:{w.get("h",340)}px"><canvas aria-hidden="true"></canvas></div><div class="cfoot"><span class="gsum"></span><span class="note">{w.get("note","illustrative")}</span></div></div>')
        return f'<section class="ah" id="top"><div class="wrap">{copy}{vis}</div></section>'
    return f'<section class="ah gsmall" id="top"><div class="wrap">{copy}</div></section>'

PAGE_CSS = (here / 'pages.css').read_text()
FLOW_JS = (here / 'flow.js').read_text()

for pg in pc.PAGES:
    head = re.sub(r'<title>[^<]*</title>', f'<title>{html.escape(pg["title"])} · 3dot14</title>', shell_head, count=1)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(pg["desc"])}">', head, count=1)
    head = head.replace('<!-- glass-orbit theme: end -->', '<!-- glass-orbit theme: end -->\n<style id="go-newpage">' + PAGE_CSS + '</style>', 1)
    head = head.replace('<!doctype html>', '<!doctype html>\n<!-- DRAFT COPY: written as placeholder text for the redesign. Review and replace before launch. Generated from advertisers.html shell. -->', 1)
    body = hero(pg) + '<div class="wrap">' + ''.join(SECS[s['type']](s, i) for i, s in enumerate(pg['sections'])) + '</div>'
    cta = re.sub(r'<h2>.*?</h2>', f'<h2>{pg["cta_h2"]}</h2>', cta_tpl, count=1, flags=re.S)
    cta = cta.replace('>Get Started <span class="ar">', f'>{pg.get("cta_btn","Get Started")} <span class="ar">')
    widget_js = ''
    if pg.get('widget'):
        widget_js = FLOW_JS + f'\ninitFlow(document.querySelector(".gflow"), {pc.js(pg["widget"])});\n'
    page = head + '<main>\n' + body + '\n' + cta + '\n' + tail_pre + widget_js + '\n})();\n' + tail_post
    page = wire(page, pg['file'])
    (repo / pg['file']).write_text(page)
    print('wrote', pg['file'], len(page))
