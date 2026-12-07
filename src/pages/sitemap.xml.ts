// sitemap.xml built from every page in the project (legal drafts and 404 excluded until approved).
import type { APIRoute } from 'astro';
const files = import.meta.glob('./**/*.{astro,md}');
import { pages } from '../data/pages';
const EXCLUDE = ['/404', '/legal/'];
export const GET: APIRoute = ({ site }) => {
  const paths = new Set<string>();
  for (const f of Object.keys(files)) {
    if (f.includes('[')) continue;
    let p = f.replace(/^\.\//, '/').replace(/\.(astro|md)$/, '').replace(/\/index$/, '') || '/';
    if (p === '') p = '/';
    if (!EXCLUDE.some(x => p.startsWith(x))) paths.add(p);
  }
  Object.keys(pages).forEach(s => paths.add('/' + s));
  const urls = [...paths].sort().map(p => `<url><loc>${new URL(p, site).href}</loc></url>`).join('');
  return new Response(`<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${urls}</urlset>`, { headers: { 'Content-Type': 'application/xml' } });
};
