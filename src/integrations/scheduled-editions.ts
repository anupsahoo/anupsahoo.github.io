// Keeps scheduled Trust Layer editions out of the built site until their date.
// Pages are already skipped by src/pages/trust-layer/[issue].astro. This removes what
// public/ copies in on its own (covers and images in public/trust-layer/NN/), then reads
// every built file and stops the build if any scheduled edition can still be found.
import type { AstroIntegration } from "astro";
import { readdir, readFile, rm } from "node:fs/promises";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { scheduled, editions, publishNow } from "../data/trust-layer";

const TEXT = /\.(html|xml|txt|json|js|css|svg|webmanifest)$/;

async function files(dir: string): Promise<string[]> {
  const out: string[] = [];
  for (const d of await readdir(dir, { withFileTypes: true })) {
    const p = join(dir, d.name);
    if (d.isDirectory()) out.push(...(await files(p)));
    else out.push(p);
  }
  return out;
}

export default function scheduledEditions(): AstroIntegration {
  return {
    name: "trust-layer-scheduled-editions",
    hooks: {
      "astro:build:done": async ({ dir, logger }) => {
        const root = fileURLToPath(dir);
        for (const e of scheduled) {
          await rm(join(root, "trust-layer", String(e.issue)), { recursive: true, force: true });
          await rm(join(root, "trust-layer", `${e.issue}.html`), { force: true });
        }
        const leaks: string[] = [];
        for (const f of await files(root)) {
          const rel = f.slice(root.length);
          for (const e of scheduled) {
            if (rel.startsWith(`trust-layer/${e.issue}/`) || rel === `trust-layer/${e.issue}.html`) leaks.push(`${rel} (file of issue ${e.issue})`);
          }
          if (!TEXT.test(f)) continue;
          const text = await readFile(f, "utf8");
          for (const e of scheduled) {
            if (text.includes(e.title) || new RegExp(`${e.href}(?![0-9])`).test(text) || text.includes(e.folder)) {
              leaks.push(`${rel} mentions issue ${e.issue}`);
            }
          }
        }
        if (leaks.length) throw new Error(`Scheduled Trust Layer editions leaked into the build:\n  ${leaks.join("\n  ")}`);
        logger.info(`now ${publishNow().toISOString()}: live ${editions.map(e => e.issue).join(", ")}`
          + (scheduled.length ? `; scheduled ${scheduled.map(e => `${e.issue} on ${e.date}`).join(", ")}, not built` : ""));
      },
    },
  };
}
