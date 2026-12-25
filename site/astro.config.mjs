import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// DOMAIN is injected by scripts/deploy-site.sh so one template serves every domain.
const domain = process.env.DOMAIN;
if (!domain) {
  throw new Error('DOMAIN env var is required. Run via ../scripts/deploy-site.sh <domain>');
}

export default defineConfig({
  site: `https://${domain}`,
  outDir: `./dist/${domain}`,
  integrations: [sitemap({
    // All savemoneytricks.co.uk pages were published/updated 10 Dec 2026
    // (scam category, 10 new guides, FAQ + schema pass). Other domains built
    // from this shared template are untouched.
    serialize(item) {
      if (domain === 'savemoneytricks.co.uk') {
        // Pages added or changed after that date.
        const later = {
          '/scam/': '2026-12-25',
          '/scam/parking-fine-text-scam-uk/': '2026-12-25',
          '/guides/': '2026-12-25',
          '/guides/private-parking-charge-do-you-have-to-pay-uk/': '2026-12-25',
        };
        item.lastmod = later[new URL(item.url).pathname] ?? '2026-12-10';
      }
      return item;
    },
  })],
  build: { inlineStylesheets: 'always' },
  compressHTML: true,
});
