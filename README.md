<p align="center">
  <img src="docs/logo.svg" alt="CulinaryState" width="420">
</p>

<p align="center"><b>From recipe text to evidence-grounded cooking state.</b><br>
A number reaches an answer only when the measurement behind it was made under the same conditions as your pot.<br>
When no measurement fits, the system says <code>UNKNOWN</code> and gives the reason.</p>

<p align="center">
  <a href="https://culinarystate-group17.vercel.app"><b>Public Explorer</b></a> ·
  <a href="docs/report/CulinaryState_Report_4page.pdf">Report (4 pages)</a> ·
  <a href="docs/report/CulinaryState_Full_Report.pdf">Full report (17 pages)</a> ·
  <a href="docs/report/CulinaryState_Slides.pdf">Slides</a> ·
  <a href="reports/final/">Evidence</a>
</p>

| | |
|---|---|
| **Course** | Computational Gastronomy (mini-project), IIIT Delhi, Monsoon 2026 |
| **Group 17** | Kush Tokas · Parv Goyal |
| **Status** | **Complete.** Submitted and presented 25 Nov 2026. This is the public release: engine, web app and the evidence behind every number |
| **Scientific freeze** | 20 Nov 2026: 8,578 tests passed, 0 failed; 28/28 credential-free release checks (run in the full research repository, which holds the licensed data) |

---

## The problem

Ask an assistant how much vitamin C survives when tomatoes are cooked, and it finds text about boiled tomatoes and repeats a
number. Whether that number applies depends on the pot: was it salted, acidic or oily, how was the food cut, how long and how
hot was it cooked? A measurement made under one set of conditions can be irrelevant under another.

**CulinaryState records what happens to the food at every step, and uses a measured number only if it was measured under
matching conditions.** Every scientific decision is made by fixed rules. A language model is used in two narrow places, and
rules check both.

<p align="center">
  <img src="reports/final/screens/13_live_answer_tomato_potato_boil.png" alt="Live console: tomatoes and potatoes boiled together; CulinaryState cites USDA's 95% measurement (EVD-002765) and the verifier passes" width="860">
  <br><sub>Live console. Tomatoes and potatoes boiled together for 20 minutes. The system cites USDA's measurement for boiled
  tomatoes, 95% (EVD-002765), and states that the measurement method is unknown. Across saved runs, the plain model with no
  evidence gave estimates 25–45 points below that measurement.</sub>
</p>

## How it works

```mermaid
flowchart LR
  R[Recipe text] --> C[Semantic compiler<br/>steps, lots, processes]
  C --> T{Ambiguity<br/>trigger}
  T -- alternative? --> L["LLM proposer<br/>must quote the recipe"]
  L --> IR
  T -- no --> IR[Typed Event IR]
  IR --> V[Invariant validator<br/>reports, never repairs]
  V --> S["Food state S_t = (G, C, Q, Y, P)<br/>UNKNOWN + reason is valid"]
  S --> E[Evidence compiler<br/>17,978-row ledger]
  E --> M[Compatibility<br/>11 conditions]
  M --> P[Claim packet<br/>allowed · forbidden · caveats · IDs]
  P --> W[Verbaliser<br/>LLM or template]
  W --> K{Claim<br/>verifier}
  K -- pass --> A[Grounded answer<br/>or abstention with reason]
  K -- violation --> F[Template fallback] --> A
```

| # | Stage | What it does |
|---|---|---|
| 1 | **Read the recipe** | Rules split it into steps and find the action, the ingredients and what each step mixes, cuts or discards. Ingredients are tracked as *lots*, so tomatoes and water in one pot become one lot. |
| 2 | **LLM proposer** | Where a recipe offers a choice ("butter or oil"), a model may propose which ingredients are alternatives. It must quote the recipe; code finds the quote and accepts the proposal only if the quote is really there. |
| 3 | **Rule check** | A validator tests every step: the quoted text exists, ingredients neither appear from nowhere nor vanish, and an unknown value is never treated as zero. |
| 4 | **Food state** | Steps are replayed into one record per food and step: history, composition (salt, acid, fat, water), conditions (medium, temperature, time, lid, piece size), evidence, and the source of every value, or `UNKNOWN` with the reason. |
| 5 | **Find evidence** | Candidate measurements for the food, process and nutrient are taken from the evidence ledger. |
| 6 | **Match conditions** | Each candidate is compared with the state on 11 conditions. An unknown condition is never a match. Salt, acid or fat added in the recipe but absent from the measurement, or an earlier cooking step, blocks a number. |
| 7 | **Claim packet** | Before any sentence exists, the system fixes what may be said: allowed and forbidden claims, required caveats, evidence IDs and the largest allowed precision. |
| 8 | **Write and verify** | A model or a fixed template phrases the packet. A verifier extracts every number and accepts it only if it is in the packet with its source ID; otherwise the template answer replaces the draft. |

**What is new.** A plain model answers from memory; retrieval finds similar text; a retention table gives one factor per food
and process. None of them checks whether the measurement fits *this* pot. The contribution is the integration: a food state
built from free recipe text, evidence matched to that state, and answers bounded before they are written, whichever model
writes the sentence.

Full design: [`docs/final/FINAL_PIPELINE_SPEC.md`](docs/final/FINAL_PIPELINE_SPEC.md) ·
[`docs/final/FINAL_STATE_SCHEMA.md`](docs/final/FINAL_STATE_SCHEMA.md) ·
[`docs/final/FINAL_ARCHITECTURE.mmd`](docs/final/FINAL_ARCHITECTURE.mmd) ·
[`docs/EVENT_IR_CONTRACT.md`](docs/EVENT_IR_CONTRACT.md)

## Results

| Deliverable | Result |
|---|---|
| **D1 · Evidence ledger** | 17,978 source-tagged rows: USDA retention factors (7,018), Bognár 2002 (7,090), Phenol-Explorer (3,870), each with a locator back to its source. 40 rows re-checked by AI reviewers: 35 match; the other 5 differ in a flag or label, never in a value. |
| **D2 · Learning from sparse data** | Process-model minus ingredient-model loss 0.0992, interval −0.0446 to 0.2401 (362 rows, 20 studies): no clear winner. |
| **D3 · Food state** | 612,782 recipes processed into 9,470,190 state rows with no exceptions. 30/30 scripted sessions replay identically. On 10 gold recipes, 44 of 50 fields agree with AI-reviewer readings. |
| **D4 · Evidence matching** | Unsupported numeric claims: **4 of 34 (12%)** for the full system against **24 of 43 (56%)** for plain retrieval. Partial risk–coverage area 0.0977 over coverage 0.45–1.0. |
| **D5 · End to end** | 74-question benchmark over eight task types; signed public Explorer; live console; four question types run end to end. |
| **LLM proposer** | Quote-first prompting raised grounded proposals from 0 to 21 on 60 cases; 17 judged well-formed by AI review. |
| **Ingredient tagger** | DeBERTa-base + CRF: macro F1 **0.9545 ± 0.0037** on a grouped split, against 0.9504 ± 0.0034 for the reproduced baseline. The standard split leaked 13.6% of test recipe families. |

### Four kinds of question

| Type | Example (recipes we wrote) | What the system does |
|---|---|---|
| Nutrient value | Tomatoes and potatoes boiled together | Cites USDA boiled tomatoes, 95% (EVD-002765); the verifier passes |
| Compare methods | Tomatoes fried: would boiling keep more? | Compares only measurements that apply; with no boiling row for this recipe, it says the comparison is unknown |
| Fix my dish | Pasta with vinegar added by mistake | Advice cites state facts; the engine checks that those facts are true |
| Trust | Potatoes boiled, then fried | **Declines.** No measurement covers boil-then-fry, so no number is given |

These come from 62 saved runs and are illustrations, not an accuracy estimate.
Saved runs: [`reports/final/showcase/`](reports/final/showcase/) · [`reports/final/screens/runs/`](reports/final/screens/runs/).

### Gallery: the best examples, side by side with a plain model

Each live screenshot shows the same hosted model answering twice: once through CulinaryState (left), once with no evidence
(right). Click any image for the full-size capture.

<table>
<tr>
<td width="50%" valign="top">
<a href="reports/final/screens/14_live_compare_tomato_potato_boil.png"><img src="reports/final/screens/14_live_compare_tomato_potato_boil.png" alt="Nutrient value: tomatoes and potatoes boiled together"></a>
<b>Nutrient value.</b> Tomatoes and potatoes boiled together. The system cites 95% (EVD-002765). The plain model says 30–50% is lost, and its number fails the same verifier (not in the evidence).
</td>
<td width="50%" valign="top">
<a href="reports/final/screens/16_live_compare_tomato_fry_compare.png"><img src="reports/final/screens/16_live_compare_tomato_fry_compare.png" alt="Compare methods: tomatoes fried, would boiling keep more"></a>
<b>Compare methods.</b> Tomatoes fried: would boiling keep more? No boiling measurement applies to this recipe, so the system declines to compare; the plain model answers from memory.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="reports/final/screens/18_live_compare_pasta_vinegar.png"><img src="reports/final/screens/18_live_compare_pasta_vinegar.png" alt="Fix my dish: pasta with vinegar added by mistake"></a>
<b>Fix my dish.</b> Pasta with vinegar added by mistake. Every state fact the advice cites is checked against the engine: 5/5 match.
</td>
<td width="50%" valign="top">
<a href="reports/final/screens/20_live_compare_potato_boil_fry.png"><img src="reports/final/screens/20_live_compare_potato_boil_fry.png" alt="Trust: potatoes boiled then fried, the system abstains"></a>
<b>Trust.</b> Potatoes boiled, then fried. The system abstains; the plain model's "15–25%" fails the same verifier (no evidence for either number).
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="reports/final/screens/02_lab_tomato_state.png"><img src="reports/final/screens/02_lab_tomato_state.png" alt="Lab: lot lineage and the food state at each step"></a>
<b>Lab.</b> The recipe compiled into lots and events; every state cell shows its basis, or UNKNOWN with the reason.
</td>
<td width="50%" valign="top">
<a href="reports/final/screens/04_compare_A-D.png"><img src="reports/final/screens/04_compare_A-D.png" alt="Compare: tomato A to D, water, salt, vinegar, oil"></a>
<b>Compare.</b> Tomato A–D differ by one ingredient each. Only A (water only) gets the 95% figure; B–D abstain because the measurement does not confirm salt, vinegar or oil.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="reports/final/screens/05_method_pipeline.png"><img src="reports/final/screens/05_method_pipeline.png" alt="Method: the 13-stage pipeline with the component inventory"></a>
<b>Method.</b> The 13-stage pipeline; the dashed box is the only LLM step, and each box links to its components.
</td>
<td width="50%" valign="top">
<a href="reports/final/screens/12_snapshot_signature_badge.png"><img src="reports/final/screens/12_snapshot_signature_badge.png" alt="Signed snapshot: signature verified in the browser"></a>
<b>Signed snapshot.</b> The public pages verify an Ed25519 signature in the browser before showing any result.
</td>
</tr>
</table>

All 20 captures: [`reports/final/screens/`](reports/final/screens/).

### Widening coverage (25 Nov 2026, after the freeze)

Most refusals turned out to be missing lookups, not mismatches. The extension in
[`tools/s183_coverage_layer.py`](tools/s183_coverage_layer.py) re-sends every added candidate through the frozen router and
compatibility check:

| 40 authored recipes | Cited a number | Refused: conditions differ | No measurement found |
|---|---:|---:|---:|
| Before | 9 | 2 | 29 |
| After | **30** (13 food-specific, 17 group) | 2 | 8 |

All 21 changes went from "no measurement" to a cited value. Both original refusals still refuse. With the extension switched
off (`CS_COVERAGE=off`), all 40 responses are byte-identical to before. Group values are always labelled as group values.
Evidence: [`reports/final/coverage/COVERAGE_REPORT.md`](reports/final/coverage/COVERAGE_REPORT.md).

## Try it

**1 · Public Explorer, no setup.** <https://culinarystate-group17.vercel.app>
Lab, Compare and Method run on a signed snapshot that your browser verifies (Ed25519). `/demo` shows saved live answers, read-only.

**2 · Web app, offline, from this repository.** Node 20 or newer. It serves the same signed snapshot:
```bash
cd web && npm ci && npm run build && npm run start     # http://localhost:3000
```

**3 · Read the engine.** Start at [`src/culinarystate/composition/claim_packet.py`](src/culinarystate/composition/claim_packet.py)
(what may be said) and [`tools/s183_coverage_layer.py`](tools/s183_coverage_layer.py) (how coverage was widened without
changing the frozen router). Docstrings state each rule and why it exists.

**4 · Live console.** [`tools/live_demo.sh`](tools/live_demo.sh) runs the engine against the evidence ledgers and recipe
corpus, which are **not** in this repository (licence and size), and calls a hosted model with your own NVIDIA NIM key.
The saved live runs it produced are in [`reports/final/screens/runs/`](reports/final/screens/runs/) and
[`reports/final/showcase/`](reports/final/showcase/).

## Repository map

| Path | Contents |
|---|---|
| [`src/culinarystate/`](src/culinarystate/) | The engine: `extraction` (recipe compiler, event graph), `state_graph` and `lotstate` (event-sourced state), `composition` (evidence compiler, claim packet, claim verifier), `mechanism` and `retrieval` (router, compatibility), `simulation` (cooking-physics scenarios), `ner` (ingredient tagger), `generation` (answer templates) |
| [`web/`](web/) | The Explorer (Next.js): Lab, Compare, Method, Demo, and the local-only Live console; `web/public/snapshot/` is the signed snapshot |
| [`tools/`](tools/) | Live-console engine (`s182_live_rag*.py`), coverage layer and probe, snapshot builder and signer, D5 runner |
| [`docs/final/`](docs/final/) | Pipeline specification, state schema, component inventory, architecture diagrams |
| [`docs/report/`](docs/report/) | The submitted report (4 pages), the full report (17 pages) and the slides (PDF and PPTX) |
| [`reports/final/`](reports/final/) | Evidence behind every number: showcase runs, screenshots, coverage results, AI-persona reviews, deck number sources (`deck/NUMBER_SOURCES.md`), compliance matrix, release card |
| [`reports/`](reports/) | Supporting results: state inventory, D4 contract metrics, NER report, simulability census, comparison runs |
| [`registry/rag/`](registry/rag/) | The compatibility-axis registry |

## Data and licences

Recipes come from five sources, each used within its licence: Food.com (522,517), Project Gutenberg (73,955), BBC Good Food
(11,934), Wikibooks (3,676) and TASTEset (700).

- **Not in this repository:** any recipe corpus or ledger data. Food.com, BBC Good Food and TASTEset text never left our machines; this release ships code, the signed snapshot built from recipes we wrote, and aggregate evidence files.
- **Public text:** Wikibooks (CC BY-SA 4.0) and Project Gutenberg (public domain in the US) may be shown or sent to a hosted model.
- **Evidence sources:** USDA retention factors (public domain); Bognár 2002; Phenol-Explorer (derived counts and IDs only; redistribution needs the authors' permission).

Per-source licence record: [`reports/final/RELEASE_CARD.md`](reports/final/RELEASE_CARD.md).

## Honest limits

- **No human verification.** All reviews of our own work (ledger rows, gold recipes, demonstration answers) were done by two AI reviewer personas. None of it is human verification, and the chef or peer review named in the proposal was not performed.
- **Diagnostics, not accuracy claims.** Benchmark figures are post hoc and model-assisted, and the pre-registered H1 and H3 decision rules were not met. There is no independent human answer key.
- **Narrow nutrient coverage.** Only vitamin C and lycopene are wired. Measurements match tomatoes, potatoes and sweet potatoes directly, and other foods only through labelled group values; the food-to-group map is AI-drafted and its scientific review is pending.
- **Evidence quality.** Evidence rows are database aggregates (tier E3), USDA values are rounded to 5%, and measurement method is not recorded, so every answer says it is unknown.

Full record: [`reports/final/DELIVERABLE_COMPLIANCE_MATRIX_2026-11-16.md`](reports/final/DELIVERABLE_COMPLIANCE_MATRIX_2026-11-16.md).

## Future work

Independent human and chef review, a larger independent gold set with hand-checked literature rows, calibrated confidence,
and wider coverage of foods, nutrients and cooking methods.

## Team

**Kush Tokas** and **Parv Goyal** contributed equally, working in relay: on some days one built and the other continued
where they left off. There is no per-area split; both shared the design, the review decisions and the writing. AI coding
assistants were used under the authors' direction, and AI-produced reviews and labels are marked as such throughout.

## References

- USDA ARS Nutrient Data Laboratory (2007). *USDA Table of Nutrient Retention Factors, Release 6.*
- Bognár, A. (2002). *Tables on weight yield of food and retention factors of food constituents for the calculation of nutrient composition of cooked foods (dishes).* BFE-R--02-03, Karlsruhe.
- Rothwell, J. A., et al. (2013). *Phenol-Explorer 3.6: polyphenol retention factors.*
- FDA/CFSAN (2003). *Approximate pH of Foods and Food Products.*
- RecipeDB (CoSyLab, IIIT Delhi); Wikibooks Cookbook; Project Gutenberg.
