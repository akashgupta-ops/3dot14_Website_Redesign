// Fails if any internal link in dist/ points to a page that doesn't exist, or if any href="#" remains.
import fs from 'node:fs'; import path from 'node:path';
const root = 'dist'; const files = [];
const walk = d => fs.readdirSync(d, { withFileTypes: true }).forEach(e => { const p = path.join(d, e.name); e.isDirectory() ? walk(p) : p.endsWith('.html') && files.push(p); });
walk(root);
const exists = href => { const clean = href.split('#')[0].split('?')[0]; if (!clean || clean === '/') return true; const p = path.join(root, clean); return fs.existsSync(p) || fs.existsSync(path.join(p, 'index.html')) || fs.existsSync(p + '.html'); };
let bad = 0, total = 0;
for (const f of files) {
  const html = fs.readFileSync(f, 'utf8');
  for (const [, href] of html.matchAll(/href="([^"]+)"/g)) {
    if (href === '#') { console.log(`dead "#" in ${f}`); bad++; continue; }
    if (!href.startsWith('/') || href.startsWith('//')) continue;
    total++; if (!exists(href)) { console.log(`broken ${href} in ${f}`); bad++; }
  }
}
console.log(`${files.length} pages, ${total} internal links checked, ${bad} problems`);
process.exit(bad ? 1 : 0);
