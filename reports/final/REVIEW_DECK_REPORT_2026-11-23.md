# Review of the final deck and report — 23 Nov 2026

**Scope.** `reports/final/CulinaryState_final.pptx` / `.pdf` (8 slides), `reports/final/CulinaryState_final_report.pdf` (11 pages), their sources (`reports/final/deck/slides.py`, `build_deck.py`, `NUMBER_SOURCES.md`, `reports/final/FINAL_REPORT_DRAFT_S179_2026-11-11.md`, `tools/screens/render_report.py`), and both speaker scripts. Branch `kush/s181-explorer-build`, HEAD `9b06202`. Every PDF page was inspected as a rendered image.

**Status.** `AI_DRAFTED` review by a coding agent. No human verified it, and it closes no deliverable and no D-085 gate. It edits no deck or report source and commits nothing.

**Copies checked.** The sha256 of each file in `submission/` matches its `reports/final/` source: report `bf9190a6…`, slides PDF `e8ff9673…`, PPTX `c98282ea…`. Two untracked PDF copies are also at the repo root (`CulinaryState_Group17_Report.pdf` and `CulinaryState_Group17_Slides.pdf`). Do not commit them by accident.

**Hard constraints.** All suggestions follow these rules:
- No invented values. UNKNOWN is an acceptable answer.
- AI review is not human verification.
- D1–D5 remain PARTIAL.
- Lineage vNext is only ever DIAGNOSTIC.
- No accuracy claims where there is no gold (NO_GOLD).
- No new architecture names.
- The demo examples are placeholders, because another agent is choosing new ones.

---

## 0. Talk length and slide budget

- **The official slot length is UNKNOWN in the repo.** Item H-7 in `handoff/DEPLOYMENT_AND_PRESENTATION_PLAN_2026-11-08.md:42` ("Talk length, which day, slot…") was never recorded as confirmed.
- D-143 (`DECISIONS.md:944`) describes the talk as "3–4 minute". The speaker script `handoff/PRESENTATION_SCRIPT_2026-11-25.md` is about 3½ minutes for 8 slides.
- `handoff/REHEARSAL_SCRIPT_2026-11-24.md` is a separate six-minute **demo run sheet** (clicks in `/compare`, `/lab` and `/live`). It does not time the slides.
- **Working budget used below:** about 4 minutes of slides, plus the live demo if the slot allows it. That gives a maximum of 10 slides at about 25 s each. Kush/Parv must confirm the real slot. If it turns out to be 6 minutes in total, keep the 10 slides and cut the demo to the one system-vs-plain query.

---

## 1. Inventory: what we built (real numbers + source)

Numbers marked † were **computed by this review** at HEAD `9b06202`, from the latest record per ID with status ACTIVE. No committed report holds them yet. If they go on a slide, first commit a small check script or JSON that reproduces them (see S27).

### Theme A — Data, scraping and ingest

| Quantity | Value | Source |
|---|---|---|
| Recipe base v1, total records | **612,782** | `reports/final/REPORT_EVIDENCE_REVIEW_2026-11-20.json` → `populations.recipe_base_v1`; `registry/recipe_source_usage_registry_v1.csv` (sum of `recipes_in_base`) |
| Food.com (Kaggle "irkaal" dump) | 522,517 | same registry. Licence: "CC0 declared by uploader; authority not verified" |
| Project Gutenberg segments | 73,955, from 338 public-domain books† | registry (338 GUTENBERG_SEGMENT rows†); `handoff/DATASETS.md` says "347 selected" as of S041 |
| BBC Good Food (A1 scrape) | 11,934 | registry; `handoff/DATASETS.md`. Third-party copyright; local only (D-003) |
| Wikibooks Cookbook (MediaWiki API) | 3,676 | registry. CC BY-SA 4.0 |
| TASTEset | 700 | registry. Licence not verified |
| Recipe texts with steps (compiler census) | **611,902** | `reports/step26/simulability_census_full_corpus_S166.json` (`texts_with_steps`) |
| Similar-title search index documents | **612,903** = 612,782 − 3,676 + 3,797 local Wikibooks | `REPORT_EVIDENCE_REVIEW_2026-11-20.json` → `similar_title_index` |
| Scraped source snapshots (SNAP ledger) | 346 active (339 SCRAPE, 7 IMPORT); 130,502,063 bytes | `reports/h_state/ledger_stats.json` → `SNAP` |
| REC ledger (recipe identity records) | 89,565 active†: Gutenberg, BBC Good Food, Wikibooks URLs | `ledgers/data/REC.jsonl`† |

**Correction to the brief.** "~612,903" is the **search index** count, not the corpus size. The corpus is the 612,782-record recipe base. The three populations are different and must not be swapped (`reports/final/REPORT_EVIDENCE_REVIEW_2026-11-20.json`).

### Theme B — Append-only ledgers and provenance

| Quantity | Value | Source |
|---|---|---|
| Evidence rows (EVD), active | **17,978**: all tier E3, 0 human-verified | `DELIVERABLE_COMPLIANCE_MATRIX_2026-11-16.md` D1; `REPORT_EVIDENCE_REVIEW…json` numeric_claims[0] |
| EVD by source | Bognár 2002: 7,090† · USDA Retention Factors R6: 7,018† · Phenol-Explorer 3.6: 3,870† | `ledgers/data/EVD.jsonl` grouped by `source_id` SRC-000141 / SRC-000001 / SRC-000012†. Matches `handoff/DATASETS.md` for USDA (7,018) and Phenol-Explorer (3,870) |
| Append-only evidence | EVD.jsonl has 57,280 history lines for 18,156 IDs, 17,978 of them active† | `ledgers/data/EVD.jsonl`† |
| Other ledgers, active rows† | KGE 45,201 · IMAP 30,294 · COND 4,414 · ALIAS 4,103 · ING 2,048 · DOC 1,967 · MOL 1,726 · SRC 488 · SVAR 224 · PROC 156 · STUDY 132 · TOOL 119 · UNIT 85 | `ledgers/data/*.jsonl`† |
| IDs minted (never reused) | 202,110† | `ledgers/data/_ids.jsonl`† |
| Ledger files / schemas | 21 data ledgers (plus `_ids`)† / 35+ JSON schemas† | `ledgers/data/`, `ledgers/schemas/` |
| "All 56,828 active ledger rows carry a provenance locator" | **Do not use.** Only WORKLOG S286 records it; no artifact is committed | `WORKLOG.md:1971` |
| FDA/CFSAN pH table | 479 rows → 140 ingredient pH bands (31 acidic, 101 low-acid, 8 inconclusive). The crosswalk is `UNVERIFIED_CROSSWALK_AI_DRAFTED` | `slides.py` s11_ph source line; D-136; `reports/final/showcase/runs/tomato-boil-vitc.json` (`ax07_ph.verify_status`) |

### Theme C — Ingredient NER (CulinaryNER-KF v1)

| Quantity | Value | Source |
|---|---|---|
| RecipeDB3 grouped split, test set | DeBERTa-base+CRF macro F1 **0.9545 ± 0.0037**, micro 0.9581 ± 0.0012 (3 seeds, 2,554 docs) | `reports/ner/culinaryner_kf_final_report.md:57-63` |
| Clean reproduced baseline | macro **0.9504 ± 0.0034**. Report: "no improvement over the clean baseline: same encoder family" | same file, §A (line 142) |
| Leakage found in the published protocol | 13.6% masked-family overlap; 5.4% exact duplicate test rows | same file, §A |
| TASTEset test set | exact micro F1 0.9371 ± 0.0024, macro 0.8772 ± 0.0122 (5 seeds, 105 docs) | same file, lines 5-12 |
| Linker | BGE-large operational; E5-large is the alternative on the accuracy–cost trade-off (Pareto) | same file, line 106 |
| Required wording | "RESEARCH HYPOTHESIS; no SOTA wording" | same file, line 3 |

### Theme D — Testing, preflight and release integrity

| Quantity | Value | Source |
|---|---|---|
| Full suite at the freeze | **8,578 passed, 5 skipped, 0 failed, 44 deselected** (3 min 53 s, Parv's Mac) | `STATUS.md` (freeze entry) |
| Test files | 418 `test_*.py`† | `tests/`† |
| Credential-free preflight | **28/28** on `f9c1816` | `STATUS.md`; `tools/preflight.sh` |
| Live presets | **10/10 reached Verify without error** (9 verified, safety skipped as expected). This is a completion check, not a correctness check | `reports/final/screens/runs/preflight_live_2026-11-20.txt` |
| Signed snapshot | Ed25519. `manifest.json` sha256 `bf0f8061…`; `--check` FRESH | `STATUS.md`; D-141 |
| Submission archive | 5,107,783 bytes; 492/492 checksums match on a fresh extract; no source/key or private-path hits | `STATUS.md` B8 row |
| Freeze | tag `freeze-2026-11-20` → `0a41d62` | `STATUS.md` |

### Theme E — State pipeline (frozen architecture)

| Quantity | Value | Source |
|---|---|---|
| Frozen flow | Recipe → Semantic compiler → Ambiguity trigger → LLM proposal (`alternative_group` only) → Typed Event IR → Invariant validator → S_t = (G,C,Q,Y,P) → Evidence compiler → Compatibility → Claim packet → Verbaliser → Claim verifier → Answer or abstention | `reports/final/screens/05_method_pipeline.png` (Explorer Method page); `docs/final/FINAL_PIPELINE_SPEC.md` |
| Full-corpus state fill | **612,782 recipes, 9,470,190 state rows, 0 exceptions raised**, 16 columns, 21 shards. Labels: DERIVED_VIEW_NOT_LEDGER, NO_HUMAN_SIGNOFF_D085; `scientific_gate_pass: false` | `reports/s179/state_dataset_fill_full_2026-11-14.json` |
| Fill rates (Food.com) | process_family 99.08% · medium 9.54% · duration 5.65% · temperature 2.71% · lid 1.67%. The rest is UNKNOWN with a reason code | same JSON, `value_rate_pct.FOODCOM` |
| Scripted sessions | 30/30 pass, with deterministic replay | `reports/del3/sessions_v1.md` |
| Compiler vs development gold | state-field match 0.11–0.20; merge/split F1 0.36–0.47; 0 replay issues. The gold is **author-accepted AI drafts and not independent** | `reports/del3/compiler_vs_gold_pooled_S179.md`; compliance matrix D3 |
| Compatibility axes | 13 in the registry: 9 IMPLEMENTED, 2 IMPLEMENTED_IN_COMPILER, 2 schema-only. "11 axes run" | `registry/rag/compatibility_axes_v1.csv`; `REPORT_EVIDENCE_REVIEW…json` |
| Lineage vNext | 29.3% of recipes change. **DIAGNOSTIC; no gold regression set** | D-134 (wording constraint) |
| Layer-1 proposer | 72B prompt v3 (quote-first): **21** span-grounded; v1: 0. Run: 59 cases in one pass plus 1 repaired call (A6). 17 judged well-formed by AI review only (ksh governs, D-139) | `reports/s180/step7_FINAL_COMPARISON_2026-11-16.md`; `STATUS.md`; D-135/D-137/D-139 |
| Vitamin-C router census, full corpus | 36,359,902 checks; DIRECT 274,058; 172,350 recipes with at least one DIRECT. **`citable: false`, `AI_ENGINEERING_DRY_RUN_COUNTS_ONLY`, `conditions_consumed: false`** | `reports/step23/router_demo_census_vitc_full_corpus_S171.json` |

### Evaluation, demo and Explorer (cross-cutting)

| Quantity | Value | Source |
|---|---|---|
| Unsupported numeric claims | B7 4/34 = 0.118; B2 (BM25 + dense) 24/43 = 0.558. **Labels: MODEL_ASSISTED_GOLD, POST_HOC_DIAGNOSTIC, NON_CITABLE**; machine checker, no human audit | `reports/s181/d4_contract_metrics.md` / `.json` |
| Recall@1/3/5 | 0.20 / 0.3417 / 0.375, n = 20. **B2 baseline list only; condition-compatible recall is degenerate (equals plain); the decision-layer retriever was not measured** | same |
| Partial AURC | B7 0.0977 over coverage 0.45–1.0, n = 40 (post hoc) | same |
| ECE | NOT_COMPUTABLE | same |
| H1 / H3 | **RULE_NOT_MET** for both. H3: B7 abstains on 0/10 gold-ABSTAIN items vs B2 3/10 | D-092 |
| D5 benchmark | 74 questions, 8 task types | compliance matrix D5; D-090 |
| Showcase | 15 saved runs: 5 clear (gap ≥10 pts), 1 narrow, 1 excluded, 5 system UNKNOWN while plain missed, 3 plain consistent or better. **DIAGNOSTIC_ONLY, SELECTED_ILLUSTRATIONS, NO_GOLD** | `reports/final/showcase/SHOWCASE.md` |
| Explorer | Next.js on Vercel, snapshot-primary; `/`, `/lab`, `/compare`, `/method` return 200 with signature verified; `/live` returns 404 in public. The live console runs locally (`tools/live_demo.sh`, NVIDIA NIM `nemotron-3-ultra-550b-a55b`) | `reports/final/DEPLOYMENT_2026-11-20.json`; `deployment/FINAL_DEPLOYMENT_ARCHITECTURE.md` |
| Explorer content | 9 signed scenarios + 8 ask outputs; 12/12 screenshots | report §5.6; `reports/final/screens/MANIFEST.json` |
| Deliverables | **D1–D5 all PARTIAL** (D1: 0 of ≥40 hand-verified rows; D3: gold not independent; D5: no chef review, and Next.js replaces the Streamlit app the contract names) | `DELIVERABLE_COMPLIANCE_MATRIX_2026-11-16.md`; D-138, D-139 |

---

## 2. Gap analysis — deck (rendered `CulinaryState_final.pdf`)

| Slide | Content gaps / errors | Styling observed on the render |
|---|---|---|
| 1 Title | Says nothing concrete about what was built: no corpus size, no five themes, no URL. | Large empty lower half. The 8.5 pt source line under the title is clutter. |
| 2 Problem | Good. The course hypotheses (H1–H4 in the brief) are absent, so the results slide later has nothing to answer back to. | 26–27 pt body, the largest in the deck. The scale is inconsistent with slides 3 and 6. |
| 3 Pipeline | Stage names **do not match the frozen architecture or the Explorer Method page**. "Event IR + validator" merges two stages. "Ambiguity trigger", "Evidence compiler" and "S_t = (G,C,Q,Y,P)" are missing. Row 2 says "Evidence retrieval" where the Method page says "Evidence compiler". No ledger or data input is shown feeding the pipeline. | The lower half of each box is empty. Arrows are #C5C2BB on #FCFBF9, contrast 1.72:1, close to invisible on a projector. Notes are 12 pt. |
| 4 Worked example | The Tomato A–D example is being **replaced** (placeholder; see S8). The on-screen reason for Tomato B in `screens/STORIES.md` names the measurement-method axis (`MEAS_HAS_3_ROWS_PE_METHOD_NULL`), but the slide and the script say salt is the reason. The snapshot carries `COMPOSITION_UNCONFIRMED_IN_SOURCE` as well. Any replacement must show the axis that actually blocks. | Table text is top-anchored in tall rows, so each cell has a band of empty space underneath. |
| 5 What is new | The CulinaryState row has an **empty third cell**. The slide states no scope limit (only vitamin C and lycopene are wired; USDA rows match three foods). | The empty cell looks unfinished. Same top-anchored cells. |
| 6 Results | **Unlabelled post-hoc numbers.** "12% vs 56%" comes without MODEL_ASSISTED_GOLD / POST_HOC and without "H3 rule not met". "0 exceptions" lacks the D-134 qualifier. "Passes all 10 preset checks" reads as correctness. Missing: data, ledgers beyond EVD, tests (8,578), preflight 28/28, the NER leakage finding. D1–D5 PARTIAL is not shown anywhere. | A plain two-column text table: six rows of equal weight, no hierarchy, no key number stands out. The source footer runs to two lines of file paths. |
| 7 Showcase | Being **replaced** (placeholder). The title "the cited value matches, the plain estimate misses" generalises from 4 selected runs. The 15-run outcome split (5 UNKNOWN, 3 plain consistent or better) is left out of the slide. The "USDA R6" column repeats the CulinaryState column. The sweet-potato row cites "BOILED IN SKIN" and "CKD FROM FRZN" for a peeled, fresh recipe. | Amber text #C77800 at 19 pt regular is **3.32:1**, below AA for text that size. The footer is a two-line file-path list. |
| 8 Summary | The live capture is unreadable when projected: the text is about 7 pt equivalent. The Explorer itself (Lab, Compare, Method) never appears in the deck, even though it is the demo. | The screenshot band is short and wide, so its type is tiny. The URL line uses wide `·` padding. |
| All | The five themes Kush asked for have no slide. Data and scraping: none. Ledgers and provenance: one row. NER: one row. Testing: none. State pipeline: no S_t or Lab visual. | Body sizes vary between 12, 15, 16, 17, 18, 19 and 26 pt. Sources are 8.5 pt with repo paths on every slide. |

**Order of the deck.** The current order is problem → pipeline → example → novelty → results → showcase → summary. It never says *what the system is built on* (data, then ledgers) before the pipeline consumes it. Results then mix engineering facts with evaluation figures. Section 4 proposes a better order.

## 3. Gap analysis — report (rendered `CulinaryState_final_report.pdf`, 11 pages)

| Section | Gaps / errors | Styling |
|---|---|---|
| Front matter | No abstract, no summary of what was built, no table of contents. | The title block is fine. |
| §1 Problem | The course question and hypotheses H1–H4 (brief §2) are never stated, so the H1/H3 sentence in §7 has nothing to point back to. | — |
| §2 Pipeline | The table is good, but the figure labels drift from the frozen names in the same way as slide 3. No data or ledger inputs appear. | Two-row figure, small boxes; acceptable. |
| §3 Worked example | Being **replaced** (placeholder). The embedded Compare screenshot is unreadable at print size. | The screenshot's body text is about 5 pt. |
| §4 Novelty | Same empty CulinaryState cell as the slide. The not-novel list is good. | — |
| §5 Results | **P0 wording risks.** (a) §5.1 never says "0 of 17,978 rows human-verified; D1 needs ≥40 hand-verified rows". A reader can take "Forty candidate literature rows … pre-checked" as meeting D1. (b) §5.2 "state-field accuracy 11–20%" rests on author-accepted AI-drafted gold, with no "not independent gold" label. (c) §5.3 presents Recall@K and AURC as D4 results without the POST_HOC_DIAGNOSTIC / MODEL_ASSISTED_GOLD labels. Recall@K is the B2 baseline list and is degenerate. (d) §5.6 does not say the Streamlit demo in the contract was replaced by the Next.js Explorer. (e) §5.7 (D2) reports no result at all; the H2 interval crossing zero is in `sections/S179_H2…` but is omitted. (f) No D1–D5 status table, while D-138/D-139 keep all five PARTIAL. | The result tables are compact and fine. "Sources:" lines with repo paths interrupt the reading flow in every subsection. |
| §6 Showcase | Being **replaced**. Only the four wins appear; the full 15-run outcome table from `SHOWCASE.md` is missing, as are its "Limits" paragraph and the labels. | Good layout. |
| §7 Summary | "Next steps" is the only limitation text, and it is one paragraph. | The live screenshot is too small to read. |
| Reproducibility | Good: 8,578 / 5 / 0 / 44 and the manifest hash. Missing: preflight 28/28, the archive checksums, and a test count by area. | — |
| Appendix A | This is the only place the data appears (Kush's theme A is buried here). Scraping and ingest method are not described. | **Page 9 holds only one paragraph and is otherwise blank.** |
| Appendix B | Fine. | Page 11 is half empty. |
| Missing | No **References** section (USDA R6, Bognár 2002, Phenol-Explorer 3.6, FDA/CFSAN 2003, TASTEset, RecipeDB3, DeBERTa, e5/BGE, NVIDIA NIM model). No ledger/provenance section. No NER detail beyond one paragraph. No testing section. | — |

---

## 4. Proposed structure

### 4a. Deck — 10 slides, about 4 min (plus the demo if the slot allows)

| # | Slide (title idea) | Time | Content (numbers from §1) |
|---|---|---|---|
| 1 | CulinaryState: from recipe text to evidence-checked cooking state | 0:10 | One line: "612,782 recipes · 17,978 evidence rows · state at every step · cited or UNKNOWN". Names, course, URL. |
| 2 | A retrieved number may not apply to your pot | 0:20 | Keep the current slide 2, plus one line with the course question (brief §2). |
| 3 | What we built: five parts | 0:35 | Five stat tiles: **Data** 612,782 recipes / 5 sources · **Ledgers** 17,978 evidence rows, append-only, 202,110 IDs never reused† · **NER** 0.9545 macro F1 on a leak-free split (leak found: 13.6% / 5.4%) · **State** 9,470,190 state rows, 0 exceptions raised · **Testing** 8,578 tests passed, preflight 28/28 |
| 4 | Data: five recipe sources, three evidence tables, each with its licence boundary | 0:25 | Per-source table (counts and acquisition: scrape / MediaWiki API / Gutenberg books / Kaggle / dataset). Evidence: USDA R6 7,018† · Bognár 7,090† · Phenol-Explorer 3,870†. Footnote on the three populations. |
| 5 | Pipeline (frozen architecture) | 0:40 | The 12 stage names exactly as on the Method page. Ledgers shown as an input to the Evidence compiler. LLM steps in amber. Novelty in one line underneath (replaces the separate novelty slide). |
| 6 | The food state at every step: S_t = (G,C,Q,Y,P) | 0:25 | Lab screenshot (`02_lab_tomato_state.png`, cropped to the timeline and State tab), plus the fill-rate strip (process family 99.08% vs duration 5.65% → the rest UNKNOWN with reasons). |
| 7 | **[PLACEHOLDER] Worked example** | 0:30 | Slot for the new example chosen by the other agent. Requirements in S8. |
| 8 | Results, with their labels | 0:30 | Grouped into *Built and checked* and *Evaluated (diagnostic)*. Small status strip: "D1–D5 PARTIAL; H1/H3 rules not met". |
| 9 | **[PLACEHOLDER] System vs plain, checked against USDA** | 0:30 | Slot for 4 new examples, plus the 15-run outcome bar. Requirements in S9. Live demo cue here. |
| 10 | Try it: public Explorer, live console, product | 0:15 | Explorer landing or Compare capture at a readable size, the URL, one line on the API product. |

### 4b. Report — suggested outline (about 12–14 pages)

0. Abstract (about 150 words) and a "What we built" box: the five themes with their numbers.
1. Problem, course question, H1–H4 (brief §2).
2. Data and ingest: move Appendix A here. Per-source acquisition method, licence boundary, the three populations.
3. Ledgers and provenance: append-only, IDs never reused, EVD by source†, tier E3, **0 human-verified**, pH crosswalk AI-drafted.
4. Pipeline: the current §2 with frozen stage names.
5. State engine: S_t blocks, 9,470,190 rows, fill rates, 30/30 sessions, development-gold scores with labels; vNext only as DIAGNOSTIC, if mentioned.
6. Ingredient NER: TASTEset and RecipeDB3, the leakage finding, the "no improvement over clean baseline" sentence.
7. Worked example: **[PLACEHOLDER]**.
8. Evaluation: D4 metrics with labels, D5 ladder, H1/H3 RULE_NOT_MET, Layer-1 (span-grounded is a code check; well-formed is an AI review), H2 diagnostic.
9. Showcase: **[PLACEHOLDER]** plus the full 15-run outcome table and its limits.
10. Explorer and deployment: snapshot-primary, signature, live console, Next.js in place of Streamlit.
11. Engineering quality and reproducibility: tests, preflight, freeze, archive checksums.
12. Deliverable status and limitations: D1–D5 PARTIAL table, human-only gaps, D-140 known defect wording.
13. Contributions · References · Appendices (business; number-source table, moved out of the body text).

---

## 5. Numbered suggestions

Priority key: **P0** = wrong, unsupported or constraint-breaking; fix before presenting. **P1** = missing context Kush asked for, or a clear readability problem. **P2** = polish.

### Constraint and wording fixes (P0)

**S1 · Target: presentation script slide 6 · P0.**
- **Change:** "processed more than 612,000 recipes without a single error" → "ran over all 612,782 recipes with no exceptions raised".
- **Evidence:** D-134 wording constraint: "no exceptions were raised, not that no recipe was parsed wrongly". `reports/s179/state_dataset_fill_full_2026-11-14.json` (`exceptions: 0`).

**S2 · Target: deck slide 6, report §5 table, script slide 6 · P0.**
- **Change:** label the 12% vs 56% figure. Suggested slide text: "Unsupported numeric claims, machine-checked: 4/34 vs 24/43 for BM25+dense retrieval (post-hoc, on our model-assisted benchmark)". Add one footnote line on the slide: "Pre-registered H1 and H3 decision rules were not met (D-092)". In the script, add "on our own benchmark, machine-checked".
- **Evidence:** `reports/s181/d4_contract_metrics.md` (labels MODEL_ASSISTED_GOLD · POST_HOC_DIAGNOSTIC · NON_CITABLE); D-092.

**S3 · Target: report §5.3 · P0.**
- **Change:** Recall@1/3/5 row → "B2 baseline list, n = 20; condition-compatible recall equals plain recall by construction; the decision-layer retriever was not measured". Add "ECE: not computable (categorical classes only)". Add the label line under the table.
- **Evidence:** `reports/s181/d4_contract_metrics.md` §1 and the outcome table.

**S4 · Target: report §5.1 · P0.**
- **Change:** add "All 17,978 rows are tier E3 and none has been verified by a human; the proposal's ≥40 hand-verified literature rows are not met (0 recorded). The 40 candidate rows were pre-checked by AI personas (D-085), which is not human verification."
- **Evidence:** compliance matrix D1 "Report wording"; `REPORT_EVIDENCE_REVIEW…json` numeric_claims[0] ("0 human-verified").

**S5 · Target: report §5.2 · P0.**
- **Change:** replace "final state-field accuracy 11–20%" with "state-field match 0.11–0.20 and merge/split F1 0.36–0.47 against 40 development recipes whose gold began as AI drafts accepted by the authors; not independent or blind gold, and the engine was developed with part of it in view, so these are development-set figures". Do not call it accuracy on the slide.
- **Evidence:** compliance matrix D3 "Report wording"; `reports/del3/compiler_vs_gold_pooled_S179.md`.

**S6 · Target: report, new §12 "Deliverable status" (or the end of §5); deck slide 8 strip · P0.**
- **Change:** add a five-row table, "D1–D5: PARTIAL", each with its one-line gap taken from the compliance matrix summary. On the deck, add one muted line on the results slide: "Deliverable status: D1–D5 PARTIAL (compliance matrix)". This is compatible with D-143, which only drops PARTIAL *headings* and requires that "no statement claims a requirement was met that was not".
- **Evidence:** `DELIVERABLE_COMPLIANCE_MATRIX_2026-11-16.md` Summary; D-138; D-139; D-143.

**S7 · Target: deck slide 6, report §5 table, script · P0.**
- **Change:** "the live console passes all 10 preset checks" → "10/10 live presets ran end to end through the verifier (completion check)".
- **Evidence:** `reports/final/screens/runs/preflight_live_2026-11-20.txt` ("10/10 presets reached Verify without error").

### Replacement slots for the new examples (P0/P1)

**S8 · Target: deck slide 4 → slide 7; report §3 → §7 · P0.**
- **Change:** turn the Tomato A–D content into a **placeholder slot** titled "Worked example: [new example]". The other agent's chosen example has to meet these acceptance checks:
  - (i) The values come from a saved run or a signed snapshot file, with its path.
  - (ii) The reason shown on screen names the axis that actually blocks the route. Check the `*_frozen_reasons` / compatibility cells; Tomato B shows the measurement-method axis while the slide said salt.
  - (iii) The state values shown at the step (medium, temperature, time, cut, composition flags) are read from the run's state trace.
  - (iv) The cited EVD id maps to a source line.
- Keep the layout pattern: one row per variant, route, system answer, plus a one-line "what the state recorded".
- **Evidence:** `web/public/snapshot/scenarios/tomato-b.json` (reason codes include `COMPOSITION_UNCONFIRMED_IN_SOURCE` and `MEAS_HAS_3_ROWS_PE_METHOD_NULL`); `reports/final/screens/STORIES.md` (Tomato B text).

**S9 · Target: deck slide 7 → slide 9; report §6 → §9 · P0.**
- **Change:** use a **placeholder slot** for the 4 new system-vs-plain examples. Retitle it without generalising, for example "Four checked examples: system vs plain, same model". Add a small outcome bar for **all** saved runs, using the classes in `SHOWCASE.md` and the counts recomputed by `tools/screens/showcase.py` for the new run set. Add the label line "Selected illustrations · not an accuracy estimate".
- Delete the duplicate "USDA R6" column; put the line number into the system cell instead.
- Consistency checks for any new example:
  - Matched USDA rows must fit the recipe. The current sweet-potato row cites "BOILED IN SKIN" and "CKD FROM FRZN" for a peeled, fresh recipe.
  - An "oil" example must not appear to contradict a worked example where oil blocks transfer. Example: "Tomatoes fried in oil" is DIRECT via EVD-002791, while Tomato D (+oil) is UNKNOWN. Explain why on the slide, or avoid the pairing.
- **Evidence:** `reports/final/showcase/SHOWCASE.md` (labels DIAGNOSTIC_ONLY, SELECTED_ILLUSTRATIONS, NO_GOLD; outcome table; Limits); `reports/final/showcase/runs/sweetpotato-boil-vitc-2.json`.

**S10 · Target: rehearsal script · P1.**
- **Change:** re-sync slide numbers and demo steps to the new deck. The `/compare` Tomato A–D opening and "showcase slide (7)" will move. Drop the **Carrots** preset from the live run, or prepare the caveat answer: the carrots parser recognised 0 structured citations, and its salt tip is doubtful (S284 "Next").
- **Evidence:** `handoff/REHEARSAL_SCRIPT_2026-11-24.md`; `STATUS.md` N3 row; `WORKLOG.md` S284.

### Adding the five themes Kush asked for (P1)

**S11 · Target: new deck slide 3, "What we built: five parts" · P1.**
- **Change:** five stat tiles with these numbers:
  - Data: 612,782 recipes from 5 source families.
  - Ledgers: 17,978 evidence rows, append-only, IDs never reused (202,110 minted†).
  - NER: 0.9545 macro F1 on a grouped split; leakage found in the standard split (13.6% / 5.4%).
  - State: 9,470,190 state rows over 612,782 recipes, 0 exceptions raised.
  - Testing: 8,578 tests passed, 0 failed; preflight 28/28.
- One number per tile at 40–48 pt, with a 14 pt caption.
- **Evidence:** §1 table sources (`REPORT_EVIDENCE_REVIEW…json`, compliance matrix, `culinaryner_kf_final_report.md`, `state_dataset_fill_full…json`, `STATUS.md`).

**S12 · Target: new deck slide 4 "Data", and report §2 (moved up from Appendix A) · P1.**
- **Change:** a per-source table with columns family · records · how acquired · licence boundary:
  - Food.com 522,517 · Kaggle dump · CC0 declared by uploader, authority unverified · local only.
  - Gutenberg 73,955 segments from 338 books† · public-domain eBooks · open.
  - BBC Good Food 11,934 · web scrape (A1) · third-party copyright, local only (D-003).
  - Wikibooks 3,676 · MediaWiki API · CC BY-SA 4.0.
  - TASTEset 700 · dataset · licence unverified, local only.
- Add a line: evidence tables USDA R6 7,018† · Bognár 2002 7,090† · Phenol-Explorer 3.6 3,870†.
- Footnote: "Compiler census 611,902 texts with steps; search index 612,903 documents."
- Do **not** reuse the old title "each used within its licence": two licences are unverified.
- **Evidence:** `registry/recipe_source_usage_registry_v1.csv` (`licence_basis`, `note`); `handoff/DATASETS.md`; `ledgers/data/EVD.jsonl`†; `REPORT_EVIDENCE_REVIEW…json`.

**S13 · Target: report, new §3 "Ledgers and provenance"; deck tile on slide 3 · P1.**
- **Change:** describe the ledger design: JSONL, append-only (a new version is a new line), latest record per ID, IDs never reused, a provenance locator back to the source line. Illustrate with EVD (57,280 history lines → 18,156 IDs → 17,978 active†). List the other ledgers with their active counts† (KGE, IMAP, COND, ALIAS, ING, DOC, MOL, SRC, STUDY, PROC, TOOL, UNIT). State "tier E3, 0 human-verified".
- **Evidence:** `CLAUDE.md` laws ("ledgers append-only; IDs never reused"); `ledgers/data/*.jsonl`†; `reports/h_state/ledger_stats.json`.

**S14 · Target: report, new §6 "Ingredient NER"; deck tile · P1.**
- **Change:** report both benchmarks: RecipeDB3 grouped split (0.9545 ± 0.0037 macro; clean baseline 0.9504 ± 0.0034) and TASTEset (micro 0.9371, macro 0.8772). Present the leakage finding (13.6% / 5.4%) as the contribution. Keep the source's own sentence "no improvement over the clean baseline: same encoder family". No SOTA wording. On the slide: "0.9545 macro F1 on a leak-free split (baseline 0.9504)".
- **Evidence:** `reports/ner/culinaryner_kf_final_report.md` lines 3, 5-12, 57-63, 142.

**S15 · Target: report, new §11 "Engineering quality"; deck tile · P1.**
- **Change:** 8,578 passed / 5 skipped / 0 failed / 44 deselected; 418 test files†; preflight 28/28 (what it checks: snapshot verify plus `--check` FRESH, no key or BBC marker shipped, public routes up and `/live` returning 404, offline chip); live 10/10 completion; archive 492/492 checksums; Ed25519 signature verified in the browser.
- **Evidence:** `STATUS.md` (freeze entry, B8 row); `tools/preflight.sh`; `reports/final/screens/runs/preflight_live_2026-11-20.txt`.

**S16 · Target: new deck slide 6, "Food state at every step"; report §5 · P1.**
- **Change:**
  - Show the S_t = (G,C,Q,Y,P) blocks next to a cropped Lab screenshot (lot lineage plus the State tab with its "basis:" lines).
  - Add a fill-rate strip for Food.com: process family 99.08%, medium 9.54%, duration 5.65%, temperature 2.71%, lid 1.67%.
  - Add the line: "everything else stays UNKNOWN with a reason; nothing is guessed (D-110)".
  - This shows the "UNKNOWN is valid" principle with real numbers.
- **Evidence:** `reports/s179/state_dataset_fill_full_2026-11-14.json` (`value_rate_pct`, labels); `reports/final/screens/02_lab_tomato_state.png`; D-110.

**S17 · Target: deck slide 3 (pipeline) and report §2 figure · P1.**
- **Change:** relabel the boxes with the **frozen stage names** used on the Explorer Method page: Recipe · Semantic compiler · Ambiguity trigger · LLM proposal (alternative_group only) · Typed Event IR · Invariant validator · S_t=(G,C,Q,Y,P) · Evidence compiler · Compatibility · Claim packet · Verbaliser · Claim verifier · Answer or abstention. Draw the ledgers (EVD, pH bands) as an input to the Evidence compiler. Either draw it natively at slide size, or crop `05_method_pipeline.png` to the diagram. No new names.
- **Evidence:** `reports/final/screens/05_method_pipeline.png`; `docs/final/FINAL_PIPELINE_SPEC.md`.

**S18 · Target: deck slide 10 and report §10 "Explorer" · P1.**
- **Change:** show the Explorer itself, using `01_landing.png` or `04_compare_A-D.png` cropped to a readable region at least 60% of the slide width. Name the pages (Lab, Compare, Method, Live) and the serving model: snapshot-primary with an Ed25519 signature, `/live` local only. In the report add: "The proposal named an 8-scenario Streamlit demo; we built a Next.js web Explorer covering the authored scenarios instead."
- **Evidence:** `deployment/FINAL_DEPLOYMENT_ARCHITECTURE.md` §1; `reports/final/DEPLOYMENT_2026-11-20.json`; compliance matrix "Two findings" §1.

**S19 · Target: report §8 (Evaluation): Layer-1 and D2 · P1.**
- **Change:**
  - Layer-1: "21 proposals whose quoted span contains the licensing coordinator (code check, D-137), from the 72B quote-first arm (59 cases in one pass plus 1 repaired call, A6); 17 judged well-formed by AI review (ksh governs, D-139); not judged consequential; no human verification packet completed."
  - D2 (H2): add the diagnostic result, "process-mean minus ingredient-mean loss 0.0992 [−0.0446, 0.2401], 362 rows / 20 clusters, interval crosses zero; DIAGNOSTIC".
- **Evidence:** `STATUS.md` (Layer-1 entry); D-135, D-137, D-139; `reports/final/sections/S179_H2_and_lineage_statements_DRAFT.md`.

**S20 · Target: report §1 and deck slide 2 · P1.**
- **Change:** state the course question and H1–H4 in one line each (brief §2). §8 then reports "H1 RULE_NOT_MET, H3 RULE_NOT_MET, H2 diagnostic, H4 not evaluated (UNKNOWN)". If H4 status is not recorded anywhere, write UNKNOWN.
- **Evidence:** `docs/Group17_MDMA_Mini_Project_Proposal_Brief.pdf` §2; D-092.

**S21 · Target: report front matter · P1.**
- **Change:** add a roughly 150-word abstract and a "What we built" box (the five themes from S11).
- **Evidence:** same as S11.

**S22 · Target: report end matter · P1.**
- **Change:** add a References section. The sources cited in the body need entries: USDA Nutrient Retention Factors R6 (2007); Bognár (2002) BFE-R--02-03; Phenol-Explorer 3.6; FDA/CFSAN pH table (2003); TASTEset; RecipeDB3; DeBERTa; e5-large-v2; BGE-large; NVIDIA nemotron-3-ultra-550b-a55b.
- **Evidence:** `ledgers/data/SRC.jsonl` (titles for SRC-000001/000012/000141); `handoff/DATASETS.md`; `reports/ner/culinaryner_kf_final_report.md`.

**S23 · Target: deck slide 5 / report §4 novelty table · P1.**
- **Change:** fill the empty "What it cannot tell" cell for CulinaryState with its scope limit, for example "Numbers only where the ledger has a matching row; today vitamin C and lycopene, USDA rows for tomatoes, potatoes, sweet potatoes". Alternatively rename the column "Limit". If the deck is cut to 10 slides, fold novelty into one line under the pipeline (slide 5).
- **Evidence:** `reports/final/showcase/SHOWCASE.md` "Limits".

### Styling (P1/P2)

**S24 · Target: all deck tables (`build_deck.py::table`) · P1.**
- **Change:** set the cell vertical anchor to middle and cut row heights to fit the text. Today, text sits at the top of 0.66–0.74 in rows with an empty band underneath (slides 4–7).
- **Evidence:** rendered PDF pages 4–7.

**S25 · Target: deck palette · P1.**
- **Change:** darken amber text, for example to about #8A5300 or darker, and check it reaches ≥4.5:1 on #FCFBF9 before use. The amber fill and border can stay. Darken the arrow/connector colour from #C5C2BB (1.72:1) to a muted ink of at least 3:1.
- **Evidence:** contrast computed by this review. #C77800 on #FCFBF9 is 3.32:1; #C5C2BB on #FCFBF9 is 1.72:1.

**S26 · Target: deck type scale · P1.**
- **Change:** use one scale: title 28 · body 18–20 · table 16–18 · captions 12 · footer 9. Today the body runs from 12 pt (slide 3 notes) to 26 pt (slide 2), and the pipeline notes at 12 pt are too small for a projector.
- **Evidence:** `slides.py` size arguments; rendered pages.

**S27 · Target: deck footers / NUMBER_SOURCES.md · P2.**
- **Change:** shorten each on-slide source to one human-readable line, for example "Source: USDA R6; saved runs 22 Nov; full paths in NUMBER_SOURCES.md". Move the file-path lists into `NUMBER_SOURCES.md` and the speaker notes. Also commit a small check (JSON or script) that reproduces every † count used on a slide (ledger counts by source, IDs minted, test files, Gutenberg books), so that `NUMBER_SOURCES.md` can point to it.
- **Evidence:** rendered pages 6–7 (two-line path footers); §1 † markers.

**S28 · Target: deck slide 8 → slide 10 screenshot; report §3 / §7 screenshots · P1.**
- **Change:** crop screenshots to the panel being discussed and scale them so body text is at least about 12 pt equivalent on the slide and at least 7 pt in print. The current live capture and the Compare capture are unreadable.
- **Evidence:** rendered deck page 8; report pages 3 and 8.

**S29 · Target: deck slide 6 → slide 8 results layout · P1.**
- **Change:** split the slide into two labelled groups. "Built and checked (engineering)": data, ledger, state run, tests, live completion. "Evaluated (diagnostic, model-assisted gold)": unsupported claims, Layer-1, NER. Give each group a big-number column, and add the PARTIAL / H1-H3 status strip (S2, S6).
- **Evidence:** §1 labels.

**S30 · Target: report pagination (`render_report.py`) · P2.**
- **Change:** stop Appendix A spilling one paragraph onto an otherwise blank page 9; keep the section together, or allow the break before the table. Move the per-subsection "Sources:" lines into a single number-source appendix table and use short bracketed references in the text.
- **Evidence:** rendered report pages 9 and 11.

**S31 · Target: deck slide 1 · P2.**
- **Change:** remove the source footnote from the title slide. Add the one-line build summary and the URL (see 4a row 1).
- **Evidence:** rendered page 1.

**S32 · Target: script slide 6 (NER line) · P2.**
- **Change:** "Our ingredient tagger scores 0.95 macro F1 on a leak-free split" → add "…matching the clean baseline; what we contribute is finding the leak in the standard split".
- **Evidence:** `reports/ner/culinaryner_kf_final_report.md` §A.

**S33 · Target: any slide or section that mentions lineage changes · P0 (conditional).**
- **Change:** if the 29.3% vNext figure or "lineage vNext" appears in the new State or pipeline content, the same sentence must carry "DIAGNOSTIC; no gold regression set". Never use "clean", "validated" or "verified".
- **Evidence:** D-134 wording constraint.

**S34 · Target: router census (optional extra data point) · P2.**
- **Change:** use the census only in the report, and only with its labels: "Vitamin-C route census over the full corpus (engineering dry run, counts only, not citable): 36,359,902 checks, 274,058 DIRECT; measured evidence applies rarely." Keep it off the slides.
- **Evidence:** `reports/step23/router_demo_census_vitc_full_corpus_S171.json` (`citable: false`, `status: AI_ENGINEERING_DRY_RUN_COUNTS_ONLY`, `conditions_consumed: false`).

**S35 · Target: report "Limitations" (inside the S6 section) · P1.**
- **Change:** add the known defect in the D-140 wording: "a known input-type defect on the in-memory simulation path, guarded by an adapter in the live console; batch results unaffected". Do not write "fixed". Also add: "D-134…D-137 are AI-delegated with Kush's concurrence; concurrence is not independent verification."
- **Evidence:** D-140; D-134–D-137 "Human concurrence" paragraphs.

---

## 6. Not changed by this review

- No numbers were altered.
- The † values are fresh counts and must be backed by a committed check before they go on a slide (S27).
- The talk length is UNKNOWN until Kush or Parv confirm it.
- The new example content is UNKNOWN until the other agent delivers it.
