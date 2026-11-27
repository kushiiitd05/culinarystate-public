# CulinaryState

**From recipe text to evidence-grounded cooking state**

*State is recorded. Evidence is checked. Unsupported claims remain UNKNOWN.*

Group 17 · Kush Tokas and Parv Goyal · Computational Gastronomy · IIIT Delhi

Submission package, revised 23 November 2026 · presentation 25 November 2026.

## Abstract

CulinaryState turns recipe text into an explicit state of the food at every step, and lets a number into an answer only when its measurement matches that state; otherwise it answers UNKNOWN with a reason. We built it over 612,782 recipes and a ledger of 17,978 evidence rows (none human-verified yet), with a quote-grounded language-model proposer (0 to 21 grounded proposals), an ingredient tagger (0.9545 macro F1 on a grouped split) and a signed public Explorer. On our own model-assisted benchmark, machine-checked and post hoc, unsupported numeric claims were 4/34 for the full system against 24/43 for the retrieval baseline. All five proposal deliverables were built and checked by ksh/prv AI-persona audits (D-085); independent human and chef review is future work (section 7).

## 1. The problem: a retrieved number may not apply to your pot

Ask an assistant how much vitamin C survives in a pot of tomatoes, and it finds a passage about boiled tomatoes and quotes its number. Whether that number applies depends on the pot: cooking changes what the food has been mixed with, how it was cut, which medium it sits in, and how long and how hot it was heated. A measurement taken under one set of conditions can be irrelevant under another.

| What an assistant does | What decides the answer |
|---|---|
| Finds a passage about boiled tomatoes and quotes its number. | Was this pot salted? Acidic? Oily? Cut? How long, how hot? |

**Key point.** We make the food's state explicit, then allow a number only if the measurement matches that state.

## 2. How it works: recipe → state → evidence → checked answer

CulinaryState works in two halves. The first turns recipe text into an explicit state of the food at every step. The second takes a question, finds evidence, checks whether that evidence's conditions match the state, and writes an answer whose every number is checked. Every scientific decision is made by deterministic code. A language model is used in two narrow places, to propose one structural field and to phrase the final answer (with a deterministic template as fallback), and code checks both.

<!-- PIPELINE_FIGURE -->

| # | Stage | What it does |
|---|---|---|
| 1 | Recipe | The recipe text, as written. |
| 2 | Semantic compiler | Segments the steps, links ingredients to ledger IDs, parses quantities, recognises each process (ID and family) and binds what each step consumes, produces or discards. Output: an event graph of MERGE, SPLIT and TRANSFORM events over ingredient lots; every value keeps its source span. |
| 3 | Ambiguity trigger | Flags an "A or B" choice that the rules skip. Every other ambiguity is recorded as UNKNOWN. |
| 4 | LLM proposal (language model) | May propose one field, an `alternative_group`. It must quote the recipe; code locates the quote and accepts the proposal only if the span holds a standalone "or" or "either". |
| 5 | Typed Event IR | Rule output and accepted proposals share one typed contract. |
| 6 | Invariant validator | Checks span round-trips, quantities, vocabulary and the invariants (lineage conservation, UNKNOWN ≠ zero, no unsupported numbers, alternatives are not conjunctions); reports violations without repairing them. |
| 7 | Food state `S_t=(G,C,Q,Y,P)` | Replays the events in order and keeps one record per food and step. **G** lineage: process, family, lot members, cut integrity, heat steps. **C** composition: salt, acid, fat and water contact, with USDA SR composition. **Q** physical conditions: medium, temperature, time, lid, piece size, plus simulated food temperature and thermal dose. **Y** route and evidence for the target. **P** provenance: every cell is a value with its basis, or UNKNOWN with a reason. |
| 8 | Evidence compiler | Takes the ledgers (evidence rows, FDA/CFSAN pH bands) as input. Chooses the axes relevant to the target and the question type, then fetches candidate rows from a structured index (ingredient, process, target) with food-graph expansion and a BM25 and dense fallback. |
| 9 | Compatibility | Compares each candidate with the state on 11 condition axes. UNKNOWN is never a match, and a mismatch on food, process, target or measurement basis rules out a direct answer. Salt, acid or fat added in the recipe but not covered by the evidence gives a context mismatch. One route per food, step and target: DIRECT, or not transferable with its reasons. |
| 10 | Claim packet | Fixes what may be said before any text exists: allowed and forbidden claims, required caveats, evidence IDs and values, maximum precision and the UNKNOWN reasons. |
| 11 | LLM verbaliser · template fallback | A language model phrases the packet. If no model call is made, or the verifier below finds a violation, a deterministic template is shown instead. |
| 12 | Claim verifier | Extracts every number from the draft, checks it against the packet's evidence values and IDs, and checks the required caveats. |
| 13 | Answer or abstention | A cited answer, or UNKNOWN with the reason. |

**Models.** Ingredient tagging uses DeBERTa-base with a CRF layer; dense retrieval uses `e5-large-v2`. The Layer-1 proposer was compared on local Qwen2.5 7B and 72B models served on the A100 server, under prompt v1 and prompt v3 (section 5.4). The one hosted model is NVIDIA `nemotron-3-ultra-550b-a55b`, used for the live console's answers and for the plain-model arm: in a probe on 14 November it was the only hosted candidate that answered at all (4.8 s, valid JSON), while the others returned 404, 503 or timed out, so the hosted comparison used it alone (`reports/s180/step7_sealed_comparison_preregistration.md`). Both arms of the console call the same model at temperature 0.

The live console routes each question by type. Nutrient questions go through the claim packet. Cooking-advice questions give the model the state trace, and every state fact it cites is checked against the trace. Food-safety questions are refused.

**Key point.** Every scientific decision is deterministic code. The language model proposes one field and phrases the answer; code checks both. The stage names are those of the Explorer Method page.

Sources: `docs/final/FINAL_PIPELINE_SPEC.md`, `docs/final/FINAL_STATE_SCHEMA.md`, `docs/EVENT_IR_CONTRACT.md`, `registry/rag/compatibility_axes_v1.csv`.

## 3. Worked example: a saved live run, traced through the pipeline

The example below is a saved run of the live console (23 November 2026). Every value in the state table is read from that run's own state trace, and the evidence line points to the line of the USDA table that the ledger row came from.

<!-- WORKED_EXAMPLE -->

**Key point.** The state records the cut, the lid, the medium and the time at the step the question asks about. They do not choose between USDA rows: cut, peel, lid and amount of water are tracked, but the row comes from food and process (plus time, temperature and medium where stated). What the state does decide is whether a row applies at all: after a boil, a later fry step turns the answer into UNKNOWN (section 6).

Sources: `reports/final/showcase/showcase_v2.json` (built from the saved runs in `reports/final/showcase/runs_v2/`), `reports/final/showcase/SHOWCASE_V2.md`.

## 4. What is new: evidence is matched to the state of the food

| Approach | What it gives | What it cannot tell |
|---|---|---|
| Plain language model | A fluent answer from memory | Where a number came from, or whether it applies to this pot |
| Retrieval-augmented generation | Passages similar to the question | Whether the measurement's conditions match this recipe |
| Retention tables | A measured factor per food and process | Which row fits a given recipe, or what was added along the way |
| **CulinaryState** | **A cited value when the state matches; a reason when it does not** | Anything its ledger has no matching row for: it answers UNKNOWN with a reason |

What is new is the integration, built around an explicit food state:

1. **Food state from free recipe text.** An event-sourced, lot-aware record of every step, with provenance on every cell, so the conditions of each step are explicit and inspectable.
2. **Condition-aware evidence transfer.** Evidence is matched to the state of the food, not to the wording of the question, and an unknown condition is never treated as a match.
3. **Answers bounded before they are written.** The claim packet fixes what may be said, and the verifier rejects any draft that goes beyond it, whichever language model writes the text.
4. **A language model licensed per trigger.** It may propose one field, only when a rule flags the need, and only with a quote that code can locate in the recipe.

The compiler rules, BM25 and dense retrieval, and templating are standard components; the contribution is how they are combined around the food state.

**How it helps.** A cook gets a number only when it applies, with its source, and otherwise sees which condition blocked it. A recipe platform can trace every number to a ledger row and the line of the original table, and can change language models without changing what may be said. For research, the UNKNOWN reasons show exactly which conditions lack measurements, which points to the data worth collecting.

## 5. Results: what we built, and how it performed

**Five deliverables.** The proposal (§4) names five deliverables. The table gives, for each, what we built, the key number and how we checked it; the sections below give the detail.

<!-- DELIVERABLES -->

| Component | Result |
|---|---|
| Evidence ledger | 17,978 source-tagged rows from USDA, Bognár and Phenol-Explorer; none human-verified yet |
| Food state | State-dataset fill over all 612,782 recipes with no exceptions raised; 30/30 scripted sessions (AI-drafted) replay |
| Evidence matching | Unsupported numeric claims, machine-checked on our model-assisted benchmark (post hoc): 12% (4/34) vs 56% (24/43) for the retrieval baseline |
| LLM proposer | Quote-first prompting: 0 → 21 grounded proposals on 60 sealed cases |
| Ingredient NER | 0.9545 macro F1 on a grouped split |
| Demo | Signed public Explorer; in the 23 November live preflight 4 of 4 presets reached Verify (a completion check, not a correctness check) |

The five contract deliverables map onto these components: D1 evidence ledger (5.1), D2 process-effect learning (5.7), D3 state tracking (5.2), D4 evidence retrieval and abstention (5.3), and D5 end-to-end answering and demonstration (5.6).

### 5.1 Evidence ledger (D1)

The ledger holds **17,978 active evidence rows** imported from USDA retention tables, Bognár tables and Phenol-Explorer. Each row records its source, tier, food matrix, process and target, and keeps a provenance locator back to the original table; for USDA rows this is the line in the source file, which the showcase in section 6 uses to check cited values. Ledgers are append-only JSONL: a new version is a new line, and the latest record per ID counts. The evidence ledger has 57,280 history lines, 18,156 IDs and 17,978 active rows, each with a locator back to the source line. An AI-persona review (ksh/prv, D-085) checked 40 ledger rows against their primary source file (14 USDA R6, 13 Bognár, 13 Phenol-Explorer): 35 match, 5 mismatch, 0 could not be checked; none of the 5 is a wrong value or unit (4 concern an estimated-value flag, 1 a food-group label), and the 13 Phenol-Explorer rows were compared with the locally cached Phenol-Explorer page, not the original papers. This is not human verification, and no ledger row has been verified by a human. Forty candidate literature rows (16 kinetics, 24 raw-versus-cooked) were pre-checked against their sources by AI reviewer personas under D-085, 28 of them against an opened source, and the CAL comparison matched **16 numeric spans** together with their metadata qualifications.

Sources: `reports/final/DELIVERABLE_COMPLIANCE_MATRIX_2026-11-16.md`, `reports/s181/human_audit/D1_literature_rows_precheck.csv`, `reports/s179/CAL_paired_AI_closeout_2026-11-13.json`.

### 5.2 Food state (D3)

The state-dataset fill ran over all **612,782** recipes in the recipe base, producing **9,470,190** state records with no exceptions raised; that is not the same as every recipe being parsed correctly, because structural consistency is not recipe-event correctness. A value is filled only from a recorded basis (D-110); otherwise it is UNKNOWN with a reason. On Food.com the share of all state rows with a value is 99.08% for process family, 9.54% medium, 5.65% duration, 2.71% temperature and 1.67% lid, and about 82% of rows are non-heat steps where those fields do not apply. It represents each ingredient lot and its event history and replays recipes deterministically: all **30 scripted sessions** pass. The rule compiler was scored on the three contract metrics against **40 development recipes** (20 BBC Good Food, 20 Food.com; AI-drafted gold accepted by the authors; not independent gold, so development-set figures) and **7 pilot recipes**: state-field match **0.11–0.20**, merge/split F1 **0.36–0.47**, and no replay issues. Mixture pH, salt fraction and fat fraction are always UNKNOWN in the current engine (masses are not grounded; deferred). An AI-persona review (ksh/prv, D-085) re-read 10 of the 40 development-gold recipes (50 final state fields, 5 pilot_20 and 5 Food.com) against the recipe text: 44 fields agree and 6 disagree. The gold is AI-drafted and accepted by the authors, not independent, and this is not human verification.

Sources: `reports/s179/state_dataset_fill_full_2026-11-14.json`, `reports/del3/sessions_v1.md`, `reports/del3/compiler_vs_gold_pooled_S179.md`.

### 5.3 Evidence matching and abstention (D4)

The compatibility check compares the recipe's conditions with each evidence row's conditions on **11 axes**: nine in the compatibility engine (matrix, state, process, temperature, time, medium, target, measurement basis, source tier) and two in the evidence compiler (pH and geometry). Each axis returns MATCH, MISMATCH, UNKNOWN_IN_SOURCE or UNKNOWN_IN_QUERY, and only compatible evidence may supply a number.

| Metric | Result |
|---|---|
| Unsupported numeric claims | Full system (rung B7) **4/34 = 12%**; retrieval baseline (rung B2, BM25 + dense hybrid) **24/43 = 56%** |
| Risk–coverage, full system | Partial AURC **0.0977** over coverage **0.45–1.00**, **40** questions |
| Retrieval baseline (B2) recall@1 / 3 / 5 | **0.20 / 0.3417 / 0.375** over **20** questions |

Labels: MODEL_ASSISTED_GOLD · POST_HOC_DIAGNOSTIC · NON_CITABLE. Machine-checked; no human audit. Sources: `registry/rag/compatibility_axes_v1.csv`, `reports/s181/d4_contract_metrics.json`, `reports/del5/d5_benchmark_preregistration_DRAFT.md`.

### 5.4 LLM proposer

The proposer may set one field, `alternative_group`, on one trigger, and a validator decides whether it propagates. Asking the model for the exact quote and locating it in code raised grounded proposals from **0** to **21** (72B, quote-first prompt) on **60** sealed cases (59 in one pass plus one repaired call); the governing AI review classified **17** as well-formed alternative groups. Four local arms were compared on the same sealed cases: Qwen2.5 7B and 72B under prompt v1 and v3 gave 0, 0, 1 and **21** grounded proposals (7B v1, 72B v1, 7B v3, 72B v3). The 7B's single v3 proposal is not a model result, because an abstention clause suppresses its output. Scale improved selection (50% to 81% of proposals naming a real choice) but grounded nothing: grounding was a protocol defect, and the quote-first prompt fixed it. An AI-persona review (ksh/prv, D-085) of the 9 proposal rows on which the two personas had diverged gives, with ksh governing, 8 well-formed alternative groups and 1 duplicate; it does not show that the proposals are correct or consequential, and it is not human verification.

Sources: `reports/s180/step7_FINAL_COMPARISON_2026-11-16.md`, `reports/final/sections/S180_freeze_results_DRAFT.md`.

### 5.5 Ingredient NER

DeBERTa-base with a CRF reached macro F1 **0.9545 ± 0.0037** on a grouped RecipeDB3 split, against **0.9504 ± 0.0034** for the reproduced baseline. We moved to the grouped split after finding that the original random protocol had **13.6%** masked-family overlap and **5.4%** duplicate test rows, so the numbers reported use a grouped split. The reproduced baseline is within seed variation of the primary model (same encoder family); what we add is finding the leak in the standard split. On TASTEset (105 test documents, 5 seeds) the same model reaches exact micro F1 **0.9371 ± 0.0024** and macro F1 **0.8772 ± 0.0122**. E5 (`e5-large-v2`) is the dense retrieval component.

Source: `reports/ner/culinaryner_kf_final_report.md`.

### 5.6 End-to-end answering and demo (D5)

The frozen benchmark has **74 questions across eight task types**, answered by five variants from a plain model (B0) to the full system (B7). The demonstration is the CulinaryState Explorer, a public web app with a signed set of **nine** authored snapshot scenarios and **eight** contractual ask outputs. The proposal named an 8-scenario Streamlit demo; we built a Next.js web Explorer with signed snapshot scenarios instead; unsupported tasks and missing evidence appear as refusals with reasons. Every public page verifies the snapshot signature in the browser. A local live console adds a same-model comparison, the pipeline view and a similar-recipe reference; the credential-free preflight passed **28/28**, and the live preflight of 23 November reached Verify on **4 of 4** presets, one per question type (a completion check, not a correctness check). The hosted model can stall or return an empty draft (`EMPTY_CONTENT`); the page then shows the deterministic template with an error chip. The eight scenarios were pre-reviewed by three AI reviewer personas (structure, food science, working cook) under D-085. An AI-persona review (ksh/prv, D-085; the personas are not chefs) of the four final demo presets judged 16 aspects: 8 acceptable and 8 acceptable with reservation, none not acceptable. Its reservations include that the pasta advice contains cooking claims the system does not verify (its check covers cited state facts only) and that the two saved pasta runs disagree on one of them. This is not the chef/peer review named in the proposal, which was not performed, and it is not human verification.

Sources: `reports/del5/d5_score_v1_D085/d5_scoring_result.json`, `reports/s181/snapshot_findings.md`, `web/public/snapshot/manifest.json`, `reports/final/screens/runs/preflight_live_2026-11-23.txt`.

### 5.7 Process-effect learning (D2)

We fit the ascorbic-acid pilot model on **seven rows from two papers** and froze the fit. The frozen Model A is NOT_VALIDATED / RESEARCH_ONLY. Cold-split and paired diagnostics test how the learned process effects hold up when foods, pairs and studies are held out, including Phenol-Explorer contrasts against the D0 baseline. On the Phenol-Explorer study-key-disjoint split, process-mean loss minus ingredient-mean loss is 0.0992 [−0.0446, 0.2401] (362 rows, 20 clusters); the interval crosses zero, so no direction is established. DIAGNOSTIC · NON_CITABLE · PRIOR_EXPOSURE_REANALYSIS. The full H2 test was not run (D-089).

Sources: `reports/step29/diag/paired_vs_d0_S179_2026-11-13.json`, `reports/step10/aa_pilot_model_a_fit_D085.json`.

### 5.8 Coverage extension for vitamin C (after the freeze)

The matching rules refuse only when a measurement does not fit the pot, but a test on 25 November showed that most refusals came earlier: the engine often found no measurement at all, although the evidence table held one. We tested **40 recipes written by us** through the engine alone (no AI model calls) and then extended the live console's lookup in three ways: answer at the last cooking step instead of a trailing "drain"; match a USDA row under each process its label lists (for example "boiled/baked"); and, where no food-specific row exists, use the Bognár measurement for the food's vegetable group. Every added candidate is passed back through the frozen router and the salt, acid and fat compatibility check, and a refusal caused by an earlier cooking step or a merged lot cannot be overridden. A group value is always labelled: the answer says it was reported for a group of vegetables, not for the named food, and states whether it includes the cooking liquid.

| Configuration | Cited, food-specific | Cited, group reference | Rejected by matching | No measurement found |
|---|---:|---:|---:|---:|
| Before (coverage off) | 9 | 0 | 2 | 29 |
| Last cooking step and process aliases | 13 | 0 | 2 | 25 |
| Default after the extension | 13 | 17 | 2 | 8 |

All 21 changed cases went from "no measurement" to a cited value; both original refusals (salted tomatoes, potatoes boiled then fried) are unchanged, and with coverage off the 40 responses are identical to the original. The four demonstration questions give identical local responses with coverage on and off. **Limits.** This is a diagnostic on 40 authored recipes, not an accuracy estimate. The food-to-group map is AI-drafted and its scientific review is pending. Bognár reports true retention, while the USDA factors may use a different basis; boiled and roasted group values include the cooking liquid, so they are not the retention of the solid food alone. Kale, okra and mushrooms are not mapped, and tomato simmering and stewing has no vetted row. The extension is a live-console layer on the branch `extend-vitc-coverage`; the frozen source, registry, ledgers and signed snapshot are unchanged, and it is not part of the public website.

Sources: `reports/final/coverage/COVERAGE_REPORT.md`, `reports/final/coverage/after_2026-11-25.json`, `reports/final/coverage/bognar_group_map_v1.csv`, `reports/final/coverage/BOGNAR_BASIS_NOTE.md`, `tools/s183_coverage_layer.py`.

## 6. Showcase: four question types, with and without the state

<!-- SHOWCASE -->

## 7. Summary: cited when the evidence fits the pot, explained when it does not

![The State panel of the Explorer's Lab: every cell shows its basis](screens/crops/02_lab_state_panel.png)

In the Explorer's Lab, each cell of the state shows the rule or table it came from (its basis), or the reason it is UNKNOWN. The same model answers the same question twice in the live console: with CulinaryState's claim packet its answer is limited to the cited evidence, and on its own it estimates, so a number outside the evidence fails the same verifier.

**What we built.** A food state from recipe text, an evidence ledger with source locators, condition-aware matching on 11 axes, a claim packet and verifier that bound every answer, and a signed public demo with a live console.

**As a product.** An evidence API for recipe platforms, with any language model on top; Appendix B gives the proposal.

**Try it.**

- Public Explorer: <!-- PUBLIC_URL -->
- Local live console: `./tools/live_demo.sh`, then open `http://localhost:3000/live`. It uses the presenter's NVIDIA NIM key and sends only authored or public recipe text.

**Findings and future work.** On the frozen 74-question benchmark the pre-registered H1 (state-aware retrieval beats text-only and dense RAG) and H3 (evidence routing with abstention lowers the unsupported-claim rate) decision rules were not met, so those runs are reported as diagnostics. The D2 finding is reported as it stands: on the study-disjoint split the process effect is not separable from the ingredient effect (the diagnostic interval crosses zero; the full H2 test was not run, D-089). The ksh/prv AI-persona audits (D-085) were completed for D1 (40 ledger rows against their source files, section 5.1), D3 (10 development-gold recipes, section 5.2), D5 (peer review of the four demo presets, section 5.6) and the Layer-1 proposals (section 5.4). The audits also listed items to fix, recorded without editing the append-only ledgers: 5 Bognár and Phenol-Explorer rows whose estimated-value flag or food-group label differs from the source, 6 gold fields that disagree with their recipe text, a sweet-potato example whose USDA row fit did not hold (dropped from the final presets), and pasta advice with cooking claims the system does not verify. Possible future work: independent human and chef review, a larger independent gold set with hand-checked literature rows, calibration (ECE), and wider coverage still: the vitamin C extension in section 5.8 raises cited answers on our 40 test recipes from 9 to 30, and kale, okra, mushrooms and the other foods without a vetted row remain.

## Where to look

**Public Explorer** (signed snapshot, verified in the browser): <!-- PUBLIC_URL --> · pages [Lab](https://culinarystate-group17.vercel.app/lab), [Compare](https://culinarystate-group17.vercel.app/compare), [Method](https://culinarystate-group17.vercel.app/method), and the public, read-only [Demo runs](https://culinarystate-group17.vercel.app/demo) page. The live console (`/live`) is local only.

**Code and artifacts** (repository [kushiiitd05/culinarystate](https://github.com/kushiiitd05/culinarystate), branch `main`):

- Evidence and other ledgers: [`ledgers/data`](https://github.com/kushiiitd05/culinarystate/tree/main/ledgers/data); ledger schemas: [`ledgers/schemas`](https://github.com/kushiiitd05/culinarystate/tree/main/ledgers/schemas)
- Data card: [`reports/DEL1_data_card.md`](https://github.com/kushiiitd05/culinarystate/blob/main/reports/DEL1_data_card.md); recipe source registry: [`registry/recipe_source_usage_registry_v1.csv`](https://github.com/kushiiitd05/culinarystate/blob/main/registry/recipe_source_usage_registry_v1.csv)
- NER: [`reports/ner`](https://github.com/kushiiitd05/culinarystate/tree/main/reports/ner), final report [`culinaryner_kf_final_report.md`](https://github.com/kushiiitd05/culinarystate/blob/main/reports/ner/culinaryner_kf_final_report.md)
- Tests: [`tests`](https://github.com/kushiiitd05/culinarystate/tree/main/tests)
- Coverage extension (after the freeze; local branch `extend-vitc-coverage`, not yet published): evidence and report in the submission archive under `reports/final/coverage/`; layer `tools/s183_coverage_layer.py`
- Showcase: [`reports/final/showcase`](https://github.com/kushiiitd05/culinarystate/tree/main/reports/final/showcase), log [`SHOWCASE_V2.md`](https://github.com/kushiiitd05/culinarystate/blob/main/reports/final/showcase/SHOWCASE_V2.md)
- Number sources for every figure in the deck and report: [`NUMBER_SOURCES.md`](https://github.com/kushiiitd05/culinarystate/blob/main/reports/final/deck/NUMBER_SOURCES.md)

**Public sources of the data** (only addresses recorded in the repository):

- USDA Table of Nutrient Retention Factors, Release 6: [PDF](https://www.ars.usda.gov/ARSUserFiles/80400525/Data/retn/retn06.pdf), [catalogue record](https://catalog.data.gov/dataset/usda-table-of-nutrient-retention-factors-release-6-2007)
- [Phenol-Explorer](http://phenol-explorer.eu/) 3.6; [Bognár (2002), KIT repository record](https://publikationen.bibliothek.kit.edu/9642002/1928)
- FDA/CFSAN pH table: [archived page](https://web.archive.org/web/20080223184205id_/http://www.cfsan.fda.gov/~comm/lacf-phs.html)
- Food.com recipes and interactions: [Kaggle](https://www.kaggle.com/) (the dataset page address is not recorded in the repository); [Wikibooks Cookbook](https://en.wikibooks.org/wiki/Cookbook); [Project Gutenberg](https://www.gutenberg.org/); [RecipeDB](https://cosylab.iiitd.edu.in/recipedb/)
- TASTEset: no address is recorded in the repository (the acquisition manifest notes an MIT licence).

## Reproducibility

Technical freeze `freeze-2026-11-20` points to `0a41d62`. The freeze suite recorded **8,578 passed, five skipped, zero failed and 44 deselected**. The snapshot signature verified and its in-memory rebuild matched disk; manifest SHA256 `bf0f80611429552b1a8264bdedf56b03fef1323630e41b896b1e3cfd81a24025`. The suite has 418 test files, and the checksums of the submission archive matched on a fresh extract at packaging. Known issue (D-140): a duration-range input-type defect on the in-memory simulation path, guarded by an adapter in the live console; batch results are unaffected; not fixed in the frozen code.

| Evidence | Artifact |
|---|---|
| Pipeline and state | `docs/final/FINAL_PIPELINE_SPEC.md`, `docs/final/FINAL_STATE_SCHEMA.md`, `docs/EVENT_IR_CONTRACT.md` |
| Deliverable mapping | `reports/final/DELIVERABLE_COMPLIANCE_MATRIX_2026-11-16.md` |
| Corpus populations | `reports/final/REPORT_EVIDENCE_REVIEW_2026-11-20.json` |
| Evidence matching and benchmark | `reports/s181/d4_contract_metrics.json`, `reports/del5/d5_score_v1_D085/` |
| Compiler and state | `reports/del3/compiler_vs_gold_pooled_S179.md`, `reports/s179/state_dataset_fill_full_2026-11-14.json` |
| Proposer and NER | `reports/s180/step7_FINAL_COMPARISON_2026-11-16.md`, `reports/ner/culinaryner_kf_final_report.md` |
| Demo observations | `reports/final/screens/MANIFEST.json`, `reports/final/screens/runs/` |
| Showcase against USDA | `reports/final/showcase/showcase_v2.json`, `SHOWCASE_V2.md`, `runs_v2/`; earlier runs: `SHOWCASE.md`, `runs/`, `tools/screens/showcase.py` |
| Number sources | [`reports/final/deck/NUMBER_SOURCES.md`](https://github.com/kushiiitd05/culinarystate/blob/main/reports/final/deck/NUMBER_SOURCES.md) |
| Freeze and execution | `STATUS.md`, `WORKLOG.md`, `DECISIONS.md` |

## Author contributions

Kush Tokas and Parv Goyal contributed equally to this work, working in relay: on some days Kush built and Parv continued where he left off, on others the reverse. There is no per-area split; both shared the design, the review decisions and the writing. AI coding assistants were used under the authors' direction; AI-produced reviews and labels are marked as such throughout.

## References

Entries are taken from the source records of the evidence ledger and the acquisition manifest where one exists. Web addresses are only those recorded in the repository; where none is recorded, none is given.

- USDA ARS Nutrient Data Laboratory (2007). *USDA Table of Nutrient Retention Factors, Release 6.* USDA ARS BHNRC. <https://www.ars.usda.gov/ARSUserFiles/80400525/Data/retn/retn06.pdf> (ledger SRC-000001).
- Bognár, A. (2002). *Tables on weight yield of food and retention factors of food constituents for the calculation of nutrient composition of cooked foods (dishes).* BFE-R--02-03, Bundesforschungsanstalt für Ernährung, Karlsruhe. <https://publikationen.bibliothek.kit.edu/9642002/1928> (ledger SRC-000141).
- Rothwell, J. A., Perez-Jimenez, J., Neveu, V., et al. (2013). *Phenol-Explorer 3.6: polyphenol retention factors (food processing).* <http://phenol-explorer.eu/retention-factors/polyphenols> (ledger SRC-000012).
- FDA/CFSAN (October 2003 version). *Approximate pH of Foods and Food Products.* Archived page: <https://web.archive.org/web/20080223184205id_/http://www.cfsan.fda.gov/~comm/lacf-phs.html>.
- RecipeDB / RecipeDB3 (CoSyLab, IIIT Delhi). <https://cosylab.iiitd.edu.in/recipedb/>.
- Wikibooks Cookbook, English Wikibooks. <https://en.wikibooks.org/wiki/Cookbook>. Project Gutenberg. <https://www.gutenberg.org/>. Food.com recipes and interactions (Kaggle). <https://www.kaggle.com/>.
- TASTEset (ingredient-annotation dataset), DeBERTa-base with a CRF layer, `e5-large-v2`, BGE-large, Qwen2.5 7B and 72B, and NVIDIA `nemotron-3-ultra-550b-a55b` (hosted model): authors, years and venues are not recorded in the repository and are to be confirmed by the authors.

## Appendix A. Data and sources

| Recipe family | Records | How acquired | Licence status | Use boundary |
|---|---:|---|---|---|
| Food.com | 522,517 | Kaggle dump | Unverified: CC0 declared by the uploader, authority not verified | Local analysis and aggregate reporting. Raw recipe text is excluded from distribution and hosted model calls. |
| Project Gutenberg | 73,955 | 338 public-domain eBooks, segmented | Public domain in the US (non-US status not assessed) | The local console may show title references. |
| BBC Good Food | 11,934 | Web scrape (A1) | Restricted: third-party copyright | Local analysis under D-003. Raw recipes and derived association rows stay outside the deployed application. |
| Wikibooks Cookbook | 3,676 | MediaWiki API | CC BY-SA 4.0, verified | Attribution and share-alike conditions apply. Eligible references carry their source. |
| TASTEset | 700 | Published dataset | Unverified | Local use only. |

The recipe-base inventory totals **612,782** records. The full-corpus compiler census found **611,902** recipe texts with steps. The local similar-title index has **612,903** documents; it substitutes the local Wikibooks input of **3,797** records for the recipe-base Wikibooks slice of **3,676**. These are distinct populations.

Evidence tables: USDA Retention Factors R6 7,018 rows · Bognár 2002 7,090 rows · Phenol-Explorer 3.6 3,870 rows (17,978 active rows). FDA/CFSAN ingredient pH is a separate reference source used in the evidence compiler. The public application ships only the filtered, signed snapshot and public build assets.

Sources: `registry/recipe_source_usage_registry_v1.csv`, `reports/step26/simulability_census_full_corpus_S166.json`, `reports/final/RELEASE_CARD.md`, `reports/final/REPORT_EVIDENCE_REVIEW_2026-11-20.json`, `ledgers/data/EVD.jsonl` (counts: `reports/final/deck/NUMBER_SOURCES.md`).

## Appendix B. Business proposal

<!-- BUSINESS_PROPOSAL -->
