# Harvested deck/report suggestions (2026-11-23)

Compiled by a read-only AI search (Haiku) over the repo `handoff/`, `reports/final/`, STATUS, WORKLOG S265–S289, DECISIONS D-130..D-143, `~/Desktop/CGAS` (CLOUD_PROMPTS, SSOT grep, research/) and `Group17_MDMA_Mini_Project_Proposal_Brief.pdf`. AI_DELEGATED_D085. Not human-verified.

Abbreviations, all under `handoff/`: PLAN = PARV_LATEST_PROMPT_2026-11-19.md; PFX = PARV_FINAL_EXECUTION_MASTER_PROMPT.md; MP16 = PARV_MASTER_PROMPT_2026-11-16.md; HO = PARV_HANDOVER_2026-11-17.md; GPT = GPT_REMAINING_TASKS_PROMPT_2026-11-20.md.

## A. Course brief
- The brief has no rubric and no deck/report format section. Its only checkable requirements are D1–D5 in §4: D1 ledger (≥1,000 rows plus ≥40 hand-verified rows); D2 sparsity completion with study-disjoint splits; D3 state engine (40 gold recipes, 30 sessions); D4 retrieval with calibrated abstention; D5 RAG, benchmark and an "8-scenario Streamlit demo".
- §7 domains: food science, data engineering, ML, systems/RAG, HCI, evaluation, safety/ethics, reproducibility.
- The compliance matrix says the switch from Streamlit to a Next.js web app must be declared.
- No explicit "five themes" list exists in the files. The closest candidates are the brief's D1–D5, and the PLAN §3 "What we did" table: Problem, Data+sources, D1–D5, Models, Tests, Negative results, What is left.

## B. Suggestions
Format: number. suggestion | source | target | date

### Design and style
1. The title states the claim. One idea per slide, at most ~30 body words, at most one figure | PLAN §2.1–2 | both | 19 Nov
2. Small mono source line in every slide footer | PLAN §2.3 | deck | 19 Nov
3. No decoration. Colour only for status (blue = grounded, amber = UNKNOWN/limit) | PLAN §2.4 | deck | 19 Nov
4. Light background; Georgia / Helvetica Neue / Menlo (PPTX does not embed fonts) | PLAN §2.6 | deck | 19 Nov
5. Report = the deck story in long form, with the same order, numbers and figures | PLAN §2.7 | report | 19 Nov
6. Show UNKNOWN and limits; one limit line per results slide | PLAN §2.5 | deck | 19 Nov (partly superseded by D-143)
7. Web app fonts: IBM Plex Sans / Source Serif 4 / JetBrains Mono | PFX §12 | app | 16 Nov
8. The colour-vision check (?vision=deut) is unimplemented: state that or drop it | PLAN §6 | both | 20 Nov

### Deck structure
9. Old 15-slide order: title, problem, compliance, pipeline, state, compatibility, tomato, plain-LLM, D4, Layer-1, pH, NER, negative, app, close | PLAN §4 | deck
10. Add slides: data (five recipe families, three evidence sources, licences), models, live, business | PLAN §4 | deck
11. Honest-limits slide second-to-last | PLAN §4; HO §6 | deck (dropped by D-143)
12. Cut slides before adding words; ≈6 min | PLAN §4 | deck
13. One live-demo slide and one honest-limits slide | HO B7 | deck
14. Never say "more accurate", "SOTA" or "validated"; say the plain model is sometimes fine | HO §4; PFX §8; GPT r8 | both
15. Forbidden words: SOTA; "clean/validated/verified" for lineage vNext; any Layer-1 accuracy number; "completed" for any deliverable | MP16 §6; PFX §8 | both
16. Preferred line: "We introduce a large-scale, composition-aware, evidence-grounded cooking-state representation and evaluate how explicit state changes scientific-evidence applicability." | PFX §8 | both
17. Also preferred: "The standard NER protocol leaks; on a clean grouped split we match the baseline." / "Every defect was found because a check failed, not because a model behaved well." | MP16 §6 | both
18. Stories use the QUESTION / PLAIN / CULINARYSTATE / WHY+limit format, pasted verbatim, with the run date | PLAN §5; GPT T5 | both
19. Old four stories: Tomato A–D, Carrots, Tomatoes vitC, Chicken refusal | PLAN §5 | both (to be REPLACED by the new 4 examples)
20. Generate every number from final artifacts; reconcile 612,782 / 611,902 / 612,903 by stating definitions | PLAN §3; PFX §19–21 | both
21. Business proposal slide and appendix: no market sizes, no accuracy claims | PLAN §7; GPT T8 | both (included; Kush to confirm)
22. Business proposal file is `reports/final/deck/BUSINESS_PROPOSAL_OPTIONAL_2026-11-20.md` | GPT | deck
23. Current 8-slide default (CS_DECK_VARIANT=full gives 20) | WORKLOG S288 | deck | 22 Nov
24. Slide 6 numbers: 612,782 / 0 exceptions; 30/30 replay; unsupported 4/34 vs 24/43; 0→21 grounded; NER 0.9545 macro F1; 10/10 presets; 17,978 active evidence rows | NUMBER_SOURCES | deck
25. Keep NUMBER_SOURCES.md current | NUMBER_SOURCES | deck
26. Presentation script: 8 slides, ~3½ min | PRESENTATION_SCRIPT | deck
27. Rehearsal: 6-minute run sheet with saved fallback | REHEARSAL_SCRIPT | deck
28. CONFLICT: the script says "612,000 recipes without a single error", but SLIDES_DRAFT_S179 says "12,774/599,971 texts fail an invariant"; reword | PRESENTATION_SCRIPT s6 | deck
29. CONFLICT: "18,000 source-tagged rows" vs 17,978 active vs 56,828 active ledger rows; pick one definition | PRESENTATION_SCRIPT; WORKLOG S286 | deck
30. Talk slot length not verified | STATUS ~294 | both
31. Slide-count history conflicts (14 / 9 / 12–15 / 18 / 8) | multiple | deck

### Report
32. Order: problem → data → D1…D5 (what, number, limit) → models → stories → negative results → what is left → demo → reproducibility index | PLAN §8 | report
33. Update the existing drafts rather than starting new ones | PLAN §8; GPT T6 | report
34. Export: MD → HTML → headless Chrome PDF; read it page by page; number appendix; forbidden-phrase grep | GPT T6 | report
35. State every unfinished item | PLAN §1, §10 | both
36. Allowed D1/D5 wording: "The chef/peer review was not performed." / "No row in the ledger has been verified by a human." | COMPLIANCE_MATRIX; GAP_CLOSURE_QUEUE | report
37. CONFLICT: D-143 (Parv, 22 Nov) dropped the PARTIAL framing, the limits slide and the per-section limitation sentences, and turned LIMITATION boxes into KEY POINTs. This conflicts with PFX §24 and PLAN §2.5/§10. Flag for Kush | DECISIONS D-143 | both
38. D-142: no fallback video, which conflicts with HO B9 / PLAN §9 | DECISIONS D-142 | both
39. Author contributions written as an equal split; Kush to confirm | D-142; S285 | report
40. Must not imply a Streamlit demo; mention the web-app substitution | COMPLIANCE_MATRIX | both
41. Never claim D1–D5 complete | GPT; COMPLIANCE_MATRIX | report
42. Label P1-A separately (author-acceptance records conflict) | GPT | report
43. The carrots "salt" advice is doubtful; caveat it or avoid it | STORIES.md 55,59 | both
44. Showcase wording "4 clear examples (5 runs)", footnote 15 runs, repeat-run point | SHOWCASE.md | both (to be REPLACED by the new examples)
45. Attribution footer on the backup slide and the report | DEPLOYMENT_AND_PRESENTATION_PLAN §2.6 | both
46. No Food.com/BBC text anywhere (D-003) | GPT r4; PLAN §6 | both
47. No private path, key or BBC/Food.com text in screenshots | PLAN §6 | both
48. Generate from frozen artifacts; include a reproducibility index | PFX §19–21 | both
49. (= 20) Reconcile recipe counts | PLAN §3 | both
50. Keynote PDF export; PPTX/PDF numbers match; footers on one line | GPT T7 | deck
51. Slide 11 chart spacing fixed in S277 | WORKLOG S265 | deck (done)
52. Confirm deck builder edits are committed | GPT T1 | deck
53. ZIP checks: unzip -t, fresh-extract hashes, no key/private/BBC | GPT §6 | both
54. README_SUBMISSION lists the deck, report, slide PDF, archive and checks | submission/README | both
55. Cite the freeze numbers: tag freeze-2026-11-20 @0a41d62; 8,578 passed / 5 skipped / 0 failed / 44 deselected | KUSH_SUBMISSION_TAKEOVER | report
56. Test counts vary across docs (5,950 … 8,578); quote only the freeze number | WORKLOG | report
57. Name the human-only gaps: D1 40 rows (0), D5 chef review, 9-row proposal packet, D3 10-gold spot-audit | PFX §1; HO §3A | report
58. Declare H1/H3 RULE_NOT_MET; H2 diagnostic (CI crosses 0); AA pilot NOT_VALIDATED; the NER protocol leak; Layer-1 0→21 grounded (no gold) | SLIDES_DRAFT_S179; PLAN §3 | both
59. Lineage vNext is DIAGNOSTIC only (29.3% changed, no gold regression set) | PFX §7 | report
60. pH, salt and fat fractions are always UNKNOWN: "a decision, not a bug" | HO §4 | report
61. Wording: "The proposal specified an 8-scenario Streamlit demo; we built an interactive web application covering the same eight scenarios" | GAP_CLOSURE_QUEUE | report
62. 12 screenshots (1600×1000) with MANIFEST.json | PLAN §6 | both
63. Preflight 10/10; 9 reach Verify; the safety preset is refused by design | preflight_live_2026-11-20.txt | deck (presets will change → rerun preflight)
64. Uncheck the plain arm for the safety preset during the demo | KUSH_SUBMISSION_TAKEOVER | deck
65. Show only the public demo URL; no tunnel or private host on slides | DEPLOY plan | deck
66. Do not use the stale FINAL_REPORT_DRAFT_S168 | DEPLOY plan | report
67. Pipeline figure (two-row) with labels matching slide 3 | WORKLOG S287/S289 | both
68. Report appendix: licences per family (Food.com, BBC local-only, TASTEset, Wikibooks CC BY-SA, Gutenberg PD; USDA SR Legacy, Phenol-Explorer, FDA/CFSAN pH) | PLAN §3; RELEASE_CARD | report
69. Data slide: five recipe families and three evidence sources; confirm the counts | PLAN §4 | deck
70. Title/dates not verified | NUMBER_SOURCES s1 | deck
71. Old dates: freeze 19, submit 21, rehearsal 24, present 25–26 Nov | PLAN | both
72. HUMAN_OPERATIONS_PACK schedule | HOP 80–82 | both
73. Five recipe families: Food.com, BBC Good Food, TASTEset, Wikibooks, Gutenberg | PLAN §3 | deck
74. 12–15 slides with speaker notes, one claim per slide pointing to its artifact | CLOUD_PROMPTS ~194 | deck (older)
75. Three new slides before the close | KUSH_REVIEW_GUIDE 90 | deck (older)
76. Slide 9 outline ok/reorder | REVIEW_SHEET Q3 | deck (older)
77. 13-slide rehearsal and Q&A fallback pack | REVIEW_SHEET P13-9 | deck (older)
78. Fallback order: Pipeline once, then saved materials | REHEARSAL footer | deck
79. Do not use carrots after D-143 | WORKLOG S286 | deck
80. Tomato A–D worked example (A DIRECT 95.0% [EVD-002765]; B–D UNKNOWN) | NUMBER_SOURCES s4 | deck
81. Showcase plain-vs-system ranges | NUMBER_SOURCES s7 | deck (to be REPLACED)
82. Live capture slide: 95.0% [EVD-002765] vs plain 60–80% | NUMBER_SOURCES s8 | deck (to be REPLACED)
