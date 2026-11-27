# KSH verdicts on the harvested suggestions (82 items)

Labels: AI_DELEGATED_D085 · ksh_AI_persona_verdict · not human verification. Review of `reports/final/review_2026-11-23/HARVESTED_SUGGESTIONS.md` against the current 8-slide deck, the 11-page report, `PRESENTATION_SCRIPT_2026-11-25.md` and `REHEARSAL_SCRIPT_2026-11-24.md` (branch `kush/s181-explorer-build`). Cross-referenced to S1..S35 in `reports/final/REVIEW_DECK_REPORT_2026-11-23.md`; S-items are not re-reviewed. No deck or report source was edited; nothing committed.

Method: `pdftotext` of both PDFs, forbidden-word, Streamlit, carrot and pptx-notes greps, `git status`, and a read of DECISIONS D-134, D-142, D-143. Laws applied: no invented values, UNKNOWN valid, AI review is not human verification, D1-D5 PARTIAL, lineage vNext DIAGNOSTIC, NO_GOLD, no new architecture names, deck about 8-10 slides.

Counts. Status: DONE 33, DUPLICATE 19, OBSOLETE 11, OPEN 12, SUPERSEDED 7. Verdicts on OPEN items: ACCEPT 6, MODIFY 6 (REJECT appears only inside item 17, whose second half is rejected; item 17 is a DUPLICATE row).

## Rulings on the explicit conflicts

**(a) Item 37 - D-143 (22 Nov, Parv) vs honesty rules (PFX s24, PLAN s2.5/s10). Verdict MODIFY.**
- Accept D-143 as to form: no PARTIAL headings, no limits slide, no per-section limitation sentences, KEY POINT boxes. Slide real estate in a 3-4 minute talk is not a law; D-143 itself says no statement may claim an unmet requirement and keeps the AI-reviewer labels.
- The laws (D1-D5 PARTIAL, AI review is not human verification, NO_GOLD, UNKNOWN valid) bind what is claimed. Required floor, carried as labels, not slides: S2 labels on slide 6 (post-hoc, model-assisted benchmark, H1/H3 rules not met); S4 and S5 sentences in report s5; S6 as one muted line on slide 6 plus one sentence in report s5 intro ('D1-D5 remain PARTIAL; open items are under Findings and next steps').
- 'Findings and next steps' names all four human-only gaps (D1 40 rows, 0 recorded; D5 chef review; 9-row proposal packet; D3 10-recipe spot-audit). Script gets a 3-line 'if asked about limits' block, like the showcase answer.
- KEY POINTs may state what a part does, never that it was verified; slide 6 'passes all 10 preset checks' becomes S7 wording. PFX s24 is not reinstated: limits live in labels and next steps.

**(b) Item 38 - D-142 (no fallback video) vs HO B9 / PLAN s9. Verdict: ACCEPT D-142; it is later and its effect is recorded as 'not included', not done.**
- Resolution: no document may claim a recording. Today the rehearsal says so; deck, report and README are silent, which is acceptable, but re-grep for 'video' and 'recording' after the rebuild.
- The fallback is the signed public Explorer, 12 screenshots and saved runs (screens/runs, showcase/runs); the run sheet already names it. After S10 re-sync, check that fallback screenshots show the new examples, not Carrots.
- Optional, human-only: a private presenter-local screen capture of saved runs, never in the ZIP and never mentioned. The live console depends on the Mac and the NIM key, so keep the 'switch to Compare/Lab, show saved responses' line.

**Item 28 (script 'without a single error').** SLIDES_DRAFT_S179 reports 12,774 of 599,971 non-BBC texts failing an invariant, and D-134 says 'no exceptions raised' does not mean 'no recipe parsed wrongly'. Use S1 ('ran over all 612,782 recipes with no exceptions raised'). Keep the 12,774 figure off slides: a different population, not reconciled to 612,782. In report s5.2 add 'structural consistency is not recipe-event correctness'.

**Item 29 ('18,000' / 17,978 / 56,828).** One definition everywhere: 17,978 active EVD rows (tier E3, 0 human-verified). 56,828 counts active ledger rows across all ledgers carrying provenance locators (WORKLOG:1971) and stays off outputs. Script becomes '17,978 evidence rows'.

**Item 43 (carrots).** Drop from the live run and rehearsal; the 'Salt the water' advice contradicts the STORIES.md note ('salt is usually reported to soften vegetable tissue') and the parser recognised 0 structured citations. Leave archive files untouched. If asked: 'cooking advice is checked for the state facts it cites, not for the chemistry'.

## Table

| # | status | verdict | change | evidence |
|---|---|---|---|---|
| 1 | OPEN | MODIFY | Keep 'title states the claim' and one idea per slide; drop the 30-word cap (slides 3 and 6 are label titles, e.g. 'What we built, and how it performed'). Retitle slide 6 as a claim: 'Built end to end; evaluated on our own benchmark (diagnostic)'. Group layout per S29. | deck.txt slides 3, 6 titles; S29 |
| 2 | DONE | - | Every slide has a mono 'Source:' line. Shortening is S27. | deck pages 1-8 footers; S27 |
| 3 | DONE | - | Light background; amber used only for LLM boxes (slide 3). Contrast fixes are S25. | deck build_deck.py palette; S25 |
| 4 | DONE | - | Georgia / Helvetica Neue / Menlo set in the builder. | reports/final/deck/build_deck.py:19 |
| 5 | DONE | - | Report sections 1-7 follow slides 2-8; same numbers and tomato figure. Must be re-synced after any deck restructure (S-outline 4a/4b). | STATUS.md B6/B7 row; report.txt sec 1-7 |
| 6 | SUPERSEDED | - | Superseded by D-143 (limit lines dropped). UNKNOWN is still shown (slides 1, 4). See ruling (a): one muted label line replaces per-slide limit lines (S2, S6). | D-143; deck slides 1, 4 |
| 7 | OBSOLETE | - | Web-app font choice; no deck or report effect. | PFX s12 (app only) |
| 8 | DONE | - | Neither deck, report nor web build mentions or implements ?vision=deut; nothing claimed. | grep deck/report text; grep web/src: no match |
| 9 | OBSOLETE | - | 15-slide order replaced by the 8-slide default (D-143) and the 10-slide proposal in review 4a. | STATUS.md B6/B7; REVIEW 4a |
| 10 | DUPLICATE-of-S12 | - | Data slide = S12; models/NER/state tiles = S11; live slide = S18; business already on slide 8 and App B. | S11, S12, S18; deck slide 8 |
| 11 | SUPERSEDED | - | Limits slide dropped by D-143. See ruling (a). | D-143 |
| 12 | SUPERSEDED | - | 'About 6 min' is the demo run sheet; talk is 3-4 min (D-143). Cut-before-adding rule still holds for the 10-slide budget. | D-143; REHEARSAL header |
| 13 | SUPERSEDED | - | Live slide DONE (slide 8 capture, S28 readability). Limits slide superseded by D-143; see ruling (a). | deck slide 8; D-143 |
| 14 | DUPLICATE-of-S9 | - | Forbidden-word grep over deck and report text is clean (no SOTA, 'more accurate', 'validated' for lineage). 'Plain is sometimes fine' is the 15-run outcome bar in S9. | pdftotext deck/report; S9 |
| 15 | DONE | - | No SOTA, 'completed', Layer-1 accuracy number, or clean/verified for vNext in either PDF ('validated event graph' = validator output, not vNext). Re-grep after the rebuild. | pdftotext grep; report.txt row 'Typed Event IR' |
| 16 | OPEN | MODIFY | Use only in the report abstract (S21), not on slides. Keep 'evaluate', add '(diagnostic; H1/H3 rules not met)'. Drop 'large-scale' unless tied to 612,782 recipes. | PFX s8; D-092; S21 |
| 17 | DUPLICATE-of-S32 | - | NER half = S14/S32. 'Every defect was found because a check failed' = REJECT: universal claim, no evidence base, and unsuited to D-143 delivered-work framing. | MP16 s6; S14, S32 |
| 18 | DONE | - | Report section 6 and slide 7 give question, plain answer, system answer, 'Why', run date and model. The limit element is covered by the S9 label line. | report.txt sec 6; deck slide 7; S9 |
| 19 | OBSOLETE | - | Old four stories (Tomato A-D, Carrots, Tomatoes vitC, Chicken) are being replaced by the new examples (S8, S9). | S8, S9 |
| 20 | DONE | - | Report Appendix A defines 612,782 / 611,902 / 612,903 as distinct populations; deck uses 612,782 only. Deck footnote is S12. | report.txt Appendix A; S12 |
| 21 | DONE | - | Slide 8 'As a product' and report Appendix B: no market sizes, no accuracy claims. Kush's confirmation remains human-only. | deck slide 8; report Appendix B |
| 22 | DONE | - | File exists and is cited in the slide 8 source line. | reports/final/deck/BUSINESS_PROPOSAL_OPTIONAL_2026-11-20.md |
| 23 | DONE | - | 8-slide default; full variant via CS_DECK_VARIANT=full. | NUMBER_SOURCES.md header; STATUS.md |
| 24 | DONE | - | All listed numbers appear on slide 6 and report s5. Labels still missing (S2, S7). | deck slide 6; S2, S7 |
| 25 | DUPLICATE-of-S27 | - | NUMBER_SOURCES rows 4, 7, 8 also need rewriting when examples are replaced. | S27, S8, S9 |
| 26 | DONE | - | Script = 8 slides, timestamps end 3:20 (about 3.5-3.75 min). | PRESENTATION_SCRIPT_2026-11-25.md |
| 27 | DONE | - | Six-minute run sheet with saved-screenshot fallback and public Explorer. | REHEARSAL_SCRIPT_2026-11-24.md |
| 28 | OPEN | MODIFY | S1 wording for the script. Do NOT put 12,774/599,971 on slides (different population, 599,971 non-BBC replay texts, not reconciled to 612,782). In report s5.2 add the S179 clause 'structural consistency is not recipe-event correctness'. See ruling. | SLIDES_DRAFT_S179:52-54; D-134 wording; S1 |
| 29 | OPEN | ACCEPT | Script slide 6: 'about 18,000 source-tagged rows' -> '17,978 evidence rows' (EVD active, tier E3, none human-verified). Keep 56,828 (all ledgers, provenance locators) off every output. | script s6; deck slide 6; STATUS.md:288; WORKLOG.md:1971 |
| 30 | OPEN | ACCEPT | Human-only: record slot length as UNKNOWN; budget 10 slides / about 4 min plus demo if the slot allows; cut demo to one system-vs-plain query if the slot is 6 min total. | STATUS.md; REVIEW sec 0 |
| 31 | OBSOLETE | - | Slide-count history resolved: 8-slide default. | STATUS.md B6/B7; NUMBER_SOURCES |
| 32 | SUPERSEDED | - | PLAN s8 order superseded by D-143 and the report outline in review 4b (S12/S13 move data and ledgers up). | D-143; REVIEW 4b |
| 33 | DONE | - | Report is rendered from the S179 sections via render_report.py; S168 draft not used. | tools/screens/render_report.py; reports/final/sections/ |
| 34 | DONE | - | PDF is built by render_report.py; every page was inspected by the S-review; my forbidden-phrase grep is clean. Appendix pagination is S30. | REVIEW header; S30 |
| 35 | SUPERSEDED | - | Superseded by D-143 for form; the substance floor is set in ruling (a). | D-143 |
| 36 | DUPLICATE-of-S4 | - | S4 supplies the D1 sentence. D5 half already present: 'Next are ... a chef review' implies it was not done. | S4; report.txt Next steps |
| 37 | OPEN | MODIFY | See ruling (a): D-143 form stands, but a label floor is mandatory. | D-143; D-138; D-139; PFX s24 |
| 38 | SUPERSEDED | ACCEPT D-142 | See ruling (b): no video; no document may claim one; fallback is the signed Explorer plus saved runs. | D-142; REHEARSAL last paragraph |
| 39 | DONE | - | Report states equal contribution and the areas each led. Kush's confirmation is human-only; AI cannot confirm it. | report.txt Author contributions; D-142 |
| 40 | DUPLICATE-of-S18 | - | Use the item-61 wording; also add one Q&A line to the script (grader may ask). | S18; COMPLIANCE_MATRIX:112-115 |
| 41 | DONE | - | No 'complete' claim for D1-D5 in either PDF. The sentence 'the five contract deliverables map onto these components' needs the status line in ruling (a). | report.txt s5; S6 |
| 42 | DUPLICATE-of-S5 | - | S5 wording ('AI drafts accepted by the authors; not independent') avoids the P1-A label. Never write 'Kush-reviewed' for P1-A; only a human settles it. | COMPLIANCE_MATRIX:60; S5 |
| 43 | OPEN | MODIFY | S10 offers drop-or-caveat; ksh: DROP Carrots from the live run and rehearsal. Leave screenshots 07/08 and STORIES.md unchanged (archive record; its Why already flags the salt tip). | STORIES.md:55-59; REHEARSAL 1:25-2:45; S10 |
| 44 | DUPLICATE-of-S9 | - | Current slide 7 footnote 'from 15 saved live runs' and the repeat-run key point are present; replaced wholesale by S9. | deck slide 7; S9 |
| 45 | DONE | - | Report Appendix A carries use boundary and CC BY-SA note; there is no backup slide in the 8-slide deck. | report.txt Appendix A |
| 46 | DONE | - | Recipe text shown is authored; fresh-extract scan found zero source/key markers. | submission/..._CHECKS.txt lines 6-7 |
| 47 | DONE | - | Scans cover PDF text and PPTX XML, not screenshot pixels: re-inspect any new screenshot before it ships. | CHECKS.txt; screens/MANIFEST.json |
| 48 | DONE | - | Report Reproducibility table plus freeze tag and manifest hash. | report.txt Reproducibility |
| 49 | DUPLICATE-of-20 | - | Same as item 20. | item 20 |
| 50 | DUPLICATE-of-S27 | - | Footers on slides 6-7 run to two lines (S27); PPTX and PDF come from one build. | deck slides 6, 7; S27 |
| 51 | OBSOLETE | - | Slide 11 does not exist in the 8-slide deck. | NUMBER_SOURCES.md |
| 52 | DONE | - | deck/ sources committed (29d336a); only the review files are untracked. | git status reports/final tools handoff; git log slides.py |
| 53 | OPEN | ACCEPT | After any rebuild: regenerate PPTX/PDF and report PDF, copy to submission/, rebuild the ZIP and SHA256SUMS, rerun unzip -t, fresh-extract hashes and the key/private/BBC scan; update CHECKS.txt. Current CHECKS describe the 20 Nov archive. | submission/CHECKS.txt; README_SUBMISSION.md |
| 54 | DONE | - | README lists report, PPTX, PDF, ZIP and CHECKS. | submission/README_SUBMISSION.md:9-13 |
| 55 | DONE | - | freeze-2026-11-20 at 0a41d62 and 8,578/5/0/44 in the report. | report.txt Reproducibility |
| 56 | DONE | - | Only the freeze number appears. | report.txt; deck |
| 57 | DUPLICATE-of-S6 | - | S6 status table carries the D1 40 rows / D5 chef review / 9-row packet / D3 spot-audit gaps. In D-143 form: name all four in 'Findings and next steps' (currently only two are named). | S6; report.txt Next steps; PARV_HANDOVER s3A |
| 58 | OPEN | ACCEPT | H1/H3, NER leak and 0 to 21 are present. H2 is S19. Residual: report 5.7 must say 'frozen Model A is NOT_VALIDATED / RESEARCH_ONLY' (it reports a fit and no label). | report.txt 5.7; DECISIONS:617; STATUS.md:221; S19 |
| 59 | DONE | - | vNext / 29.3% appear in neither output; S33 stays as a conditional guard. | grep deck/report; S33 |
| 60 | OPEN | ACCEPT | Report 5.2: 'reported as UNKNOWN unless the recipe grounds them' -> 'always UNKNOWN in the current engine (masses are not grounded; deferred)'. Matches the handover, which calls it a decision, not a bug. | report.txt 5.2; PARV_HANDOVER_2026-11-17.md:104-105 |
| 61 | DUPLICATE-of-S18 | - | Use this exact sentence in S18. | S18; COMPLIANCE_MATRIX:115 |
| 62 | DONE | - | 12 screenshots at 1600 px width plus MANIFEST.json. Readability is S28. | reports/final/screens/; S28 |
| 63 | OPEN | ACCEPT | Rerun tools/preflight.sh after the new presets/examples are chosen and update the deck/report/rehearsal counts. The log says '10/10 reached Verify' while the harvest says 9 plus a refused safety preset; wording is S7. | preflight_live_2026-11-20.txt:44-47; S7, S10 |
| 64 | DONE | - | Run sheet: clear the model-send checkbox for the safety preset. | REHEARSAL 4:50-5:30 |
| 65 | DONE | - | Only the public URL and './tools/live_demo.sh' appear; no tunnel or private host. | deck slide 8 |
| 66 | DONE | - | Report sources are the S179 sections, not S168. | render_report.py; sections/ |
| 67 | DUPLICATE-of-S17 | - | Deck and report figures use identical 8-box labels, which drift from the frozen names (S17). | S17 |
| 68 | DUPLICATE-of-S12 | - | Report Appendix A already lists use boundaries per recipe family; evidence-table licences and the 'licence unverified' wording are S12. | report.txt Appendix A; RELEASE_CARD:36; S12 |
| 69 | DUPLICATE-of-S12 | - | Confirm counts as the S12 table. | S12 |
| 70 | OPEN | MODIFY | Title slide cites PARV_LATEST_PROMPT for '25-26 Nov'. Keep names. Dates need Kush/Parv confirmation; if unconfirmed write UNKNOWN or omit (S31 already removes the footnote). Report front matter has the same dates. | deck slide 1; report p1; NUMBER_SOURCES row 1 |
| 71 | OBSOLETE | - | Old schedule (freeze 19, submit 21, rehearsal 24) is past. | PLAN |
| 72 | OBSOLETE | - | 9 Nov plan, superseded by PLAN (19 Nov) and D-142/D-143. | HUMAN_OPERATIONS_PACK |
| 73 | DUPLICATE-of-S12 | - | Same five families as the S12 table (the report appendix already has them). | S12; report.txt Appendix A |
| 74 | OBSOLETE | - | 12-15 slides with notes replaced by D-143's 8-slide deck. The PPTX has no speaker notes; the script file carries them. | D-143; pptx has no notesSlides |
| 75 | OBSOLETE | - | Three-new-slides instruction of 15 Nov is superseded. | KUSH_REVIEW_GUIDE:90 |
| 76 | OBSOLETE | - | Slide 9 outline of the old 13-15 slide deck. | REVIEW_SHEET Q3 |
| 77 | OBSOLETE | - | 13-slide rehearsal pack; replaced by the 8-slide script and run sheet. | REVIEW_SHEET P13-9 |
| 78 | DONE | - | Run sheet footer: Pipeline once, then saved materials. | REHEARSAL last para |
| 79 | DUPLICATE-of-S10 | - | Deck, script and report contain no carrots. Rehearsal still uses the Carrots preset (item 43 ruling). | grep deck/report/script; REHEARSAL |
| 80 | DONE | - | A DIRECT 95.0% [EVD-002765], B-D UNKNOWN are on slide 4 and report s3. Reason axis fix is S8. | deck slide 4; S8 |
| 81 | DUPLICATE-of-S9 | - | Plain ranges (25-50, 30-50, 70-80, 60-70) on slide 7 are replaced by S9. | S9 |
| 82 | DUPLICATE-of-S28 | - | Slide 8 capture and report s7 'plain 60-80% loss' are replaced when the capture is recropped (S28). | S28 |

## OPEN + ACCEPT/MODIFY items not already covered by an S-item

- 28 (MODIFY): add 'structural consistency is not recipe-event correctness' to report s5.2; keep 12,774 off slides.
- 29 (ACCEPT): script slide 6 uses 17,978 evidence rows, not 'about 18,000'.
- 30 (ACCEPT): talk slot length stays UNKNOWN until Kush/Parv confirm; plan 10 slides / about 4 min plus demo.
- 37 (MODIFY): D-143 form stands; add status sentence in report s5 and the limits block in the script.
- 43 (MODIFY): drop Carrots from the rehearsal live run.
- 53 (ACCEPT): regenerate submission copies, ZIP, SHA256SUMS and CHECKS after the rebuild.
- 58 (ACCEPT): label frozen Model A NOT_VALIDATED / RESEARCH_ONLY in report 5.7.
- 60 (ACCEPT): pH, salt fraction and fat fraction are 'always UNKNOWN' in the current engine; fix report 5.2.
- 63 (ACCEPT): rerun preflight after the new presets are chosen and update the counts.
- 70 (MODIFY): confirm presentation dates; otherwise UNKNOWN or omit.
- 1 (MODIFY) and 16 (MODIFY): claim-style slide titles; abstract sentence with the diagnostic qualifier.

Human-only, not decidable by AI: slot length (30), dates (70), equal-contribution confirmation (39), business-slide confirmation (21), P1-A label (42), and every D1-D5 human item.
