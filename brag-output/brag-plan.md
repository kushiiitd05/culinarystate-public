# /brag plan: CulinaryState (20 s, landscape 1920x1080, 30 fps, tone: polished)
### AS BUILT — verified against the live site (culinarystate-group17.vercel.app) and README before render.

**What it is:** a system that answers cooking-nutrition questions with a published number only when that measurement was
taken under the same conditions as your recipe; otherwise it says UNKNOWN and why.
**Who for:** anyone who asks an AI "how much vitamin C is left?" and gets a confident guess.
**Sets it apart:** it checks whether the measurement fits *this pot* before a sentence is written.
**Hook:** the plain model's confident guess, flagged by the verifier.
**Share caption:** see share-copy.txt.

Built as a single HTML/CSS/JS "scene" page (`work/scene.html`) reusing the site's real design tokens (colors, chip
styles, `.st-match`/`.st-unknown` state language) from `web/src/app/globals.css`, its real Google-Fonts stack (IBM
Plex Sans, Source Serif 4, JetBrains Mono), and its real logo mark (`docs/logo.svg`), driven by a pure
`renderAt(t)` function of time so every frame is reproducible. Captured at 1920x1080 with `playwright-core` against
the Playwright-cached Chromium already on this machine (no new installs beyond the `playwright-core` npm package,
which does not download a browser itself). Music is a from-scratch synthesized bed (`work/audio.py` → `work/music.wav`,
numpy/scipy): 120 BPM, soft four-on-the-floor kick, warm 3-harmonic pad with one chord change per scene, airy pluck
arpeggio on the beat grid, and a gentle bell + noise-swell accent at each cut — all low-passed and soft-clipped, no
harsh transients. Mixed 20.00s exactly, mean -14.6 dB / peak -3.6 dB (no clipping).

Transitions are staggered, not crossfaded: each scene fades out to pure background over 0.35s, holds ~0.2s at
background, then the next scene fades in over 0.35s — verified with mid-transition stills (see `work/stills/`) so no
muddy double-exposure at any cut.

| # | Time | Scene | On screen (real copy/UI, verbatim or exact figures) |
|---|---|---|---|
| 1 | 0.0–3.0 | Hook | Typed question (verbatim, from the site's own Demo-runs question field): "How much vitamin C remains in the tomatoes after this recipe?" → plain-LLM answer (verbatim first sentence, Demo runs page): "Boiling tomatoes for 20 minutes with the lid on typically destroys 50–75% of their vitamin C through heat degradation and leaching into the cooking water." → red flag chip using the real verifier label (seen live on `/live`): "Same verifier: NUMBER_WITHOUT_EVIDENCE_ID" |
| 2 | 3.0–6.0 | Reveal | Logo (real mark + wordmark) + the two README hero sentences, verbatim: "A number reaches an answer only when the measurement behind it was made under the same conditions as your pot." / "When no measurement fits, the system says UNKNOWN and gives the reason." |
| 3 | 6.0–10.0 | Highlight 1 | Two-panel contrast mirroring the real Demo-runs layout: "Plain LLM · no state" vs. "CulinaryState · with the state", real green `DIRECT · evidence applies` chip, real cited figure "95.0% of vitamin C remains in the tomatoes after boiling", real evidence id "EVD-002765" |
| 4 | 10.0–14.0 | Highlight 2 | "Compare · Tomato A–D" (verbatim page title + subtitle), panning across 4 real cards: Tomato A = green DIRECT/95.0%/EVD-002765; B/C/D = real UNKNOWN·abstains chip + real reason code `MEAS_HAS_3_ROWS_PE_METHOD_NULL` |
| 5 | 14.0–17.0 | Highlight 3 | Numbers straight from the README/live site: 612,782 recipes · 17,978 evidence rows · unsupported numeric claims 12% (CulinaryState) vs 56% (plain retrieval) |
| 6 | 17.0–20.0 | Outro | Logo + `culinarystate-group17.vercel.app` + "Lab, Compare and Method run on a signed snapshot — verified in your browser." (scoped to the three pages the README actually claims this for) |

No personal data: only the authors' own self-written recipes and public UI copy from the live, public deployment.

## What didn't match the original draft, and how it was resolved
- The draft's hook line ("30-50% is lost" / chip "numbers with no evidence: 30") was a plausible paraphrase but not
  an exact quote, and the live `/live` page's plain-LLM answer is non-deterministic between sessions (a second
  capture read "Approximately 30-50% of the vitamin C... is lost"). Resolved by quoting the **saved, versioned**
  Demo-runs copy instead (`/demo`, backed by `reports/final/showcase/runs_v2/stew-tomato-vitc.json`, commit
  `9b06202`), which is stable and explicitly marked as saved output rather than a fresh live call — and by using the
  real verifier label text (`NUMBER_WITHOUT_EVIDENCE_ID`) instead of the ambiguous "numbers with no evidence: 30" chip.
- The draft's "Live compare" and "Compare Tomato A-D" views do exist, confirmed live via Playwright
  (`work/live_demo.png`, `work/live_compare.png`) and matching the repo's own
  `reports/final/screens/14_live_compare_tomato_potato_boil.png` and `04_compare_A-D.png` — no invented UI.
- The draft's outro claim ("Signed snapshot, verified in your browser") was broadly true but unscoped. The site's own
  Demo-runs page explicitly says its data is "Not part of the signed snapshot ... served unsigned." Resolved by
  scoping the outro line to "Lab, Compare and Method" only, matching the README's actual claim and the on-site
  "signature verified" badge.
- All headline numbers (612,782 recipes; 17,978 evidence rows; 12% vs 56% unsupported claims; EVD-002765; 95.0%)
  were cross-checked against both the live site and README and are verbatim/exact.
