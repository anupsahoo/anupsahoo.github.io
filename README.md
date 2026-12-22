# Beyond Models

The source of [anupsahoo.github.io](https://anupsahoo.github.io), the blog behind [The Trust Layer](https://anupsahoo.github.io/trust-layer), a biweekly newsletter on evals and agent reliability by Anup Sahoo.

Every Trust Layer edition on the site runs its code live in the browser. The same scripts live in [anupsahoo/trust-layer](https://github.com/anupsahoo/trust-layer), with a `check.py` that runs the checks on your own agent's logs.

## Run the site locally

```bash
npm ci
npm run dev      # http://localhost:4321
npm run build    # static site in dist/
```

Built with [Astro](https://astro.build) and Tailwind. Pushing to `master` builds the site and deploys it to GitHub Pages.

## Where things are

| Path | What it holds |
| --- | --- |
| `src/pages/trust-layer/` | One page per Trust Layer edition |
| `src/data/trust-layer.ts` | The list of editions shown on the home page and the index |
| `src/pages/` | Landscape, architecture, playbook and learning path articles |
| `public/trust-layer/` | Cover, data and output images for each edition |
| `src/data/article-index.json` | The article index. A change here on `master` drafts the subscriber email |

## License

The site's source code is under the [MIT license](LICENSE). The articles, images and other written content are copyright Anup Sahoo, all rights reserved.
