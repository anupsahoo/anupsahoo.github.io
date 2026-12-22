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
| `src/editions/` | One file per Trust Layer edition, `NN.astro` |
| `src/pages/trust-layer/[issue].astro` | Builds a page for each edition that is live by its date |
| `src/data/trust-layer.ts` | Every edition with its publish date. Only live ones reach the home page, the index and the next links |
| `src/integrations/scheduled-editions.ts` | After the build, removes files of scheduled editions and fails if any trace of one is left |
| `crosspost/` | Markdown copies for dev.to and Hashnode, unpublished, made by `scripts/crosspost.py` |
| `src/pages/` | Landscape, architecture, playbook and learning path articles |
| `public/trust-layer/` | Cover, data and output images for each edition |
| `src/data/article-index.json` | The article index. A change here on `master` drafts the subscriber email |

## Schedule an edition

Each edition in `src/data/trust-layer.ts` has a `date`. It goes live at 03:30 UTC (09:00 IST) on that day. Before then it is not built at all: no page, no cover, no card on the home page or the index, no next link from the edition before it.

`.github/workflows/deploy.yml` builds and deploys every day at 03:35 UTC, as well as on every push to `master`. So an edition merged early appears on its date with nobody doing anything. GitHub turns scheduled workflows off after 60 days with no activity in the repo; if that happens, turn it back on from the Actions tab.

To add an edition, for example 25, put three things on `master` before its date:

1. `src/editions/25.astro`, the page. Copy the newest edition's file and change the body, the files, the title and description, the issue number in `date="The Trust Layer · Issue 25"` and `<EditionFooter issue={25} />`, and the script name in `data-script` and `runpy.run_path`. The cover goes first in the body: `<p><img src="/trust-layer/25/TL_25_cover.webp" alt="the title" loading="eager"></p>`.
2. `public/trust-layer/25/TL_25_cover.webp`, the cover, 1600 by 800.
3. The entry in `src/data/trust-layer.ts`. Edition 25's entry is already there, commented out, with its date. Fill in `title`, `number`, `line` and `folder`, then uncomment it.

Then, if you want the markdown copy, run `python3 scripts/crosspost.py --all`.

See what the site looks like on any date by faking the clock:

```bash
PUBLISH_NOW=2027-02-16T04:00Z npm run build   # the build log lists what is live and what is scheduled
```

## License

The site's source code is under the [MIT license](LICENSE). The articles, images and other written content are copyright Anup Sahoo, all rights reserved.
