// Package the approved static website without installing dependencies.
import { cpSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = dirname(fileURLToPath(import.meta.url));
const output = join(root, 'dist');
const configuredUrl = process.env.SITE_URL ||
  process.env.VERCEL_PROJECT_PRODUCTION_URL ||
  process.env.VERCEL_URL;

let siteUrl = '';
if (configuredUrl) {
  const url = new URL(configuredUrl.includes('://') ? configuredUrl : 'https://' + configuredUrl);
  if (url.protocol !== 'https:' || url.username || url.password || url.search || url.hash) {
    throw new Error('SITE_URL must be a public HTTPS URL without credentials, query or fragment.');
  }
  siteUrl = url.href.replace(/\/+$/, '');
}
const escapeAttr = value => value.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

let html = readFileSync(join(root, 'index.html'), 'utf8');
for (const tag of ['property="og:image"', 'name="twitter:image"']) {
  const pattern = new RegExp('(<meta ' + tag + ' content=")[^"]*(">)');
  if (!pattern.test(html)) throw new Error('Missing metadata: ' + tag);
  html = html.replace(pattern, (_, start, end) => start + escapeAttr(siteUrl + '/cover.png') + end);
}
const ogUrl = /<meta property="og:url" content="[^"]*">\n?/;
if (!ogUrl.test(html)) throw new Error('Missing metadata: og:url');
html = html.replace(ogUrl, siteUrl ? '<meta property="og:url" content="' + escapeAttr(siteUrl + '/') + '">\n' : '');

rmSync(output, { recursive: true, force: true });
mkdirSync(output, { recursive: true });
for (const file of ['styles.css', 'filters.js', 'cover.png', 'assets']) {
  cpSync(join(root, file), join(output, file), { recursive: true });
}
writeFileSync(join(output, 'index.html'), html);
console.log('Static site built in dist/' + (siteUrl ? ' for ' + siteUrl : ' (local preview)'));
