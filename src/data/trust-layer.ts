// The Trust Layer editions shown on the home page, the index page and under each edition.
//
// Each edition has a publish date. It goes live at 03:30 UTC (09:00 IST) on that date.
// Until then it is not built at all: no page, no cover, no card, no next link.
// The daily scheduled deploy (.github/workflows/deploy.yml) rebuilds the site, so an
// edition appears on its date with nobody pushing anything.
//
// To test, fake the clock: PUBLISH_NOW=2027-01-19T04:00Z npm run build
export const TRUST_LAYER_REPO = "https://github.com/anupsahoo/trust-layer";

export const PUBLISH_TIME_UTC = "03:30";

export interface Edition {
  issue: number;
  date: string; // YYYY-MM-DD, goes live at PUBLISH_TIME_UTC on this day
  href: string;
  title: string;
  number: string;
  line: string;
  cover: string;
  folder: string;
}

// The moment this build treats as now. PUBLISH_NOW overrides the clock, for tests.
export function publishNow(): Date {
  const fake = process.env.PUBLISH_NOW;
  const now = fake ? new Date(fake) : new Date();
  if (Number.isNaN(now.getTime())) throw new Error(`PUBLISH_NOW is not a date: ${fake}`);
  return now;
}

export function goesLiveAt(e: Edition): Date {
  return new Date(`${e.date}T${PUBLISH_TIME_UTC}:00Z`);
}

// Every edition, live or scheduled, oldest first.
export const allEditions: Edition[] = [
  {
    issue: 16,
    date: "2026-11-09", // 16 to 21 were already live before dates were added: the day each page reached master
    href: "/trust-layer/16",
    title: "One Paragraph. That Is All It Took to Hack My Agent.",
    number: "5 of 5",
    line: "tuning attacks hidden in tool output changed something. With a guard on every write, 0 of 15.",
    cover: "/trust-layer/16/TL_16_cover.webp",
    folder: "tl-16-tool-attack",
  },
  {
    issue: 17,
    date: "2026-11-09",
    href: "/trust-layer/17",
    title: "I Trusted My Agent Judge. It Was Guessing the Whole Time.",
    number: "Kappa 0.00",
    line: "for a judge that agreed with the human 80% of the time. A rubric judge reached 0.93.",
    cover: "/trust-layer/17/TL_17_cover.webp",
    folder: "tl-17-judge",
  },
  {
    issue: 18,
    date: "2026-11-09",
    href: "/trust-layer/18",
    title: "My Agent Did Nothing and Scored 100%.",
    number: "3 of 12",
    line: "effects were right for an agent that scored 12 of 12 on its replies.",
    cover: "/trust-layer/18/TL_18_cover.webp",
    folder: "tl-18-effects",
  },
  {
    issue: 19,
    date: "2026-11-09",
    href: "/trust-layer/19",
    title: "Passed Once. Failed Forever.",
    number: "39%",
    line: "of tasks passed five runs in a row. One run at a time, the score was 80%.",
    cover: "/trust-layer/19/TL_19_cover.webp",
    folder: "tl-19-pass-k",
  },
  {
    issue: 20,
    date: "2026-12-22",
    href: "/trust-layer/20",
    title: "Every Agent Passed. The Team Failed.",
    number: "150 of 200",
    line: "refunds were right for the customer. Every agent's own test was above 94%.",
    cover: "/trust-layer/20/TL_20_cover.webp",
    folder: "tl-20-team",
  },
  {
    issue: 21,
    date: "2026-12-22",
    href: "/trust-layer/21",
    title: "My Agent Got Worse. My Score Did Not.",
    number: "94% to 52%",
    line: "refund answers right, week 1 to week 10. The reported score was 92.8% both weeks.",
    cover: "/trust-layer/21/TL_21_cover.webp",
    folder: "tl-21-drift",
  },
  {
    issue: 22,
    date: "2027-01-05",
    href: "/trust-layer/22",
    title: "My Agent Was Sure. It Was Wrong.",
    number: "51 of 139",
    line: "wrong answers came with 90 or more. It said 95% sure on average and was right 86%.",
    cover: "/trust-layer/22/TL_22_cover.webp",
    folder: "tl-22-sure",
  },
  {
    issue: 23,
    date: "2027-01-19",
    href: "/trust-layer/23",
    title: "The Checklist That Stopped 3 Launches.",
    number: "3 of 3",
    line: "planted faults shipped on the score alone. The same five items, run on each release, stopped all 3.",
    cover: "/trust-layer/23/TL_23_cover.webp",
    folder: "tl-23-checklist",
  },
  {
    issue: 24,
    date: "2027-02-02",
    href: "/trust-layer/24",
    title: "I Priced the Run. Not the Result.",
    number: "48.8%",
    line: "of the lean setup's spend bought no reliable result. ₹3.27 per solved task, ₹4.42 per reliably solved one.",
    cover: "/trust-layer/24/TL_24_cover.webp",
    folder: "tl-24-cost",
  },
  {
    issue: 25,
    date: "2027-02-16",
    href: "/trust-layer/25",
    title: "My Agent Gave Up. Nobody Was Told.",
    number: "71 of 400",
    line: "tickets ended with the work not done, nobody holding them and the customer told nothing true, on the worst of 100 seeds. A close step, a step budget and a sweep took it to 0.",
    cover: "/trust-layer/25/TL_25_cover.webp",
    folder: "tl-25-giveup",
  },
  {
    issue: 26,
    date: "2027-03-02",
    href: "/trust-layer/26",
    title: "My Agent Handed It Over. Nobody Picked It Up in Time.",
    number: "41 to 7",
    line: "handoffs nobody picked up within 24 hours, median of 100 seeds, once handoffs came before other work. A named owner with no breach action did worse than that on 98 of 100. On the typical seed, 41 of the 42 late handoffs were raised at the weekend.",
    cover: "/trust-layer/26/TL_26_cover.webp",
    folder: "tl-26-handoff",
  },
  {
    issue: 27,
    date: "2027-03-16",
    href: "/trust-layer/27",
    title: "My Agent Asked First. Nobody Tested the Yes.",
    number: "18 of 60",
    line: "bad requests caught by a reviewer whose log showed 98.7% approved in a median 3.6 seconds. Planted known-bad requests measured a catch rate, 38.3%, that moves with the planted rate. Asking less and showing the change lifted the real catch.",
    cover: "/trust-layer/27/TL_27_cover.webp",
    folder: "tl-27-approvals",
  },
  {
    issue: 28,
    date: "2027-03-30",
    href: "/trust-layer/28",
    title: "My Agent's Record Was Wrong. Every Check Believed It.",
    number: "23 of 392",
    line: "status labels were wrong as shipped, and every earlier check took them as true. On the typical seed, 100 hand checks gave the fix the same verdict as the shipped record. Across 100 seeds it passed on 42, and on 92 with 200 checks.",
    cover: "/trust-layer/28/TL_28_cover.webp",
    folder: "tl-28-audit",
  },
  {
    issue: 29,
    date: "2027-04-13",
    href: "/trust-layer/29",
    title: "Real Agents Pass Once. All Four Times Is 14 to 27 Points Lower.",
    number: "14 to 27 points",
    line: "lower when all 4 runs of a task must pass than on one run, in every agent and domain of 4,448 real tau2-bench runs. Agent D in retail: 66.0% on one run, 38.6% on all 4.",
    cover: "/trust-layer/29/TL_29_cover.webp",
    folder: "tl-29-real",
  },
];

const NOW = publishNow();

// The editions that are live at NOW. Everything on the site reads this list.
export const editions: Edition[] = allEditions.filter(e => goesLiveAt(e) <= NOW);

// Scheduled editions, not built yet. The build removes their files and fails if any trace of them is left.
export const scheduled: Edition[] = allEditions.filter(e => goesLiveAt(e) > NOW);
