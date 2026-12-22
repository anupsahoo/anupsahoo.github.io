import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';

export default defineConfig({
  site: 'https://anupsahoo.github.io',
  output: 'static',
  // Astro 7 strips the whitespace between inline elements; keep it, so links and words never run together.
  compressHTML: false,
  integrations: [mdx()],
  build: {
    format: 'file'
  },
  markdown: {
    shikiConfig: {
      theme: 'github-dark',
    },
  },
});
