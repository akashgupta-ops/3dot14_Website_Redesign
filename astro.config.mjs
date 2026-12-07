import { defineConfig } from 'astro/config';

// Static output: every page is plain HTML, so it can be hosted free on
// Cloudflare Pages, Netlify or GitHub Pages. Interactive demos are small
// scripts that load only on the pages that use them.
export default defineConfig({
  site: 'https://3dot14.co',
  output: 'static',
  trailingSlash: 'ignore',
  build: { format: 'directory' },
});
