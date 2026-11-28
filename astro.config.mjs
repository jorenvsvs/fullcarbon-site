import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: 'https://www.fullcarbon.studio',
  trailingSlash: 'never',
  build: { format: 'file' },
  integrations: [sitemap()],
  // Old Wix URLs -> new pages (GitHub Pages has no _redirects support,
  // so Astro writes small forwarding pages for these).
  redirects: {
    '/about': '/',
    '/contact': '/#contact',
    '/blank-2': '/',
    '/blank-2-3-1': '/',
    '/template': '/#work',
    '/mystic-helmets-1': '/mystic-helmets',
    '/dakine-connect-1': '/dakine-connect',
    '/north-windsurfing-1': '/north-windsurfing',
  },
});
