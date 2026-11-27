# AI-persona verification of the four human-only gaps — summary

**`AI_DELEGATED_D085` · `NOT_HUMAN_VERIFIED` · `NO_HUMAN_SIGNOFF_D085`** · 23 Nov 2026. Personas `ksh` (structure and
contract) and `prv` (food science, consequence), one model; `ksh` governs where they differ (D-139). Written only into
`ksh_AI_persona_verdict`, `prv_AI_persona_verdict` and `governing_AI_verdict`; every human-named column in the CSVs is
empty. No ledger row, `src/` file or existing report was edited; no network, no live model call, no commit. Closes no
deliverable and no D-085 gate.

Files (all in `reports/final/review_2026-11-23/`): `AI_PERSONA_D1_40rows.csv`, `AI_PERSONA_D3_spotaudit.csv`,
`AI_PERSONA_D5_peer_review.md`, `AI_PERSONA_proposal_packet.csv`, this file.

## Counts per verdict

| Item | n | ksh | prv | governing (ksh) |
|---|---|---|---|---|
| **D1** ledger rows vs primary source | 40 | 35 MATCH · 5 MISMATCH · 0 CANNOT_CHECK | 36 MATCH · 3 MISMATCH · 1 CANNOT_CHECK | **35 MATCH · 5 MISMATCH · 0 CANNOT_CHECK** |
| **D3** gold state fields vs recipe text | 50 fields, 10 recipes | 44 AGREE · 6 DISAGREE · 0 CANNOT_CHECK | 46 AGREE · 3 DISAGREE · 1 CANNOT_CHECK | **44 AGREE · 6 DISAGREE · 0 CANNOT_CHECK** |
| **D5** four demo examples, 4 aspects each | 16 cells | 8 ACCEPTABLE · 7 WITH_RESERVATION · 1 NOT_ACCEPTABLE | 2 · 14 · 0 | **8 · 7 · 1** |
| **Layer-1 proposal packet** (the 9 divergent rows) | 9 | 8 SLOT_LABEL · 1 DUPLICATE | 5 NOT_A_CHOICE · 4 REAL_CHOICE | **8 SLOT_LABEL · 1 DUPLICATE** |

D1 by stratum (governing): USDA R6 14 of 14 MATCH; Bognár 9 MATCH and 4 MISMATCH of 13; Phenol-Explorer 12 MATCH and 1
MISMATCH of 13. Selection: seed 20261123 (`random.Random`, sorted ACTIVE EVD ids, latest version per id); USDA 6 demo ids
(EVD-002765, 002791, 002583, 002609, 002635, 002687) + 8 drawn; Bognár 11 retention + 2 weight-yield rows drawn; PE 13
drawn. D3 selection: same seed, 5 of the 20 pilot_20 v1.1 recipes (R011207, R009987, R003456, R010532, R001894) and 5 of
the 20 Food.com v1.1 recipes (FC464207, FC351670, FC484761, FC155520, FC100067).

## Mismatches found (recorded here only; ledgers untouched)

**D1, 5 rows. None is on a value, unit, process or nutrient. Value and unit matched on all 40.**
- **EVD-011617, EVD-013981, EVD-014073 (Bognár).** The cell value is right, but the source PDF shades the cell: grey
  with italics = "preliminary recommended" (a 1.0 default where no data exist) in the first two, grey = "estimated
  value" in the third. The ledger has `modifiers.estimated = False` and (first two) records the 1.00 as a censored
  lower bound, as if observed. Source: `bognar_2002.pdf` pp. 47, 57, 58.
- **EVD-011716 (Bognár).** Methionine cell is not shaded in the PDF (p.48) but the ledger has `estimated = True`. The
  flag comes from a nutrient-name list in `src/culinarystate/ingest/bognar.py` (ESTIMATED), which its own comment says
  stands in for the shading lost in text extraction. Over-flagging, so the cautious direction.
- **EVD-007472 (Phenol-Explorer).** `food_group` is `Seeds / ` (sub-group empty); the cached list page gives
  `Seeds / Pulses - Beans - Common bean` (the sub-group is printed on the first row of its block and blank below).
  **Supplementary count, outside the 40:** 797 of the 3,870 ACTIVE Phenol-Explorer rows (20.6%) have an empty sub-group
  where the cached list page has one. Not verified row by row beyond that comparison.
- Sample-level only: 4 of 11 sampled Bognár retention rows disagree with the PDF shading. Do not extrapolate to the 6,594.

**D1 source-side concerns (matched, not mismatches).** EVD-008420 (tofu, daidzein): Phenol-Explorer borrows a yield
of 2.75 from textured soy protein, giving RF 3.66 for boiled tofu. EVD-007203: ledger direction DECREASE (RF 0.80,
includes yield 0.68) while the displayed contents rise 18.75%. EVD-007472 and EVD-007236: ledger `percent_change` is
computed from contents rounded to two decimals and disagrees with the page RF. EVD-009726: sample stored at 38 C sits
under "stored at room temperature".

**D3, 6 fields (governing DISAGREE).** R010532 final location left as "low oven" after the platter step (both
personas); FC100067 stew quantity counts both bouillon "cubes" and "powder" where the text says one or the other (both);
FC155520 strained solids carry last process "stir" instead of the straining (both); R011207 hot sauce kept out of the
served entity while lemon and soured cream in the same clause are merged; R003456 last process "pour" where the final
verb is mixing; FC484761 no closing serve event. No recipe text is reproduced in the CSV (BBC and Food.com text stays
in `data/raw`); fields are cited by ingredient-line (L) and step (S) index.

**D5, 1 NOT_ACCEPTABLE cell.** Sweet-potato example, USDA row fit: two of the four cited rows (`BOILED IN SKIN`, `CKD
FROM FRZN,BOILED`) contradict the stated recipe (peeled); the pick's own explanation says the recipe does not mention
skins. Also noted: both cited tomato rows pool two methods and read 95; the plain model's ranges in the potato
boil-then-fry example are about 10 points below its own stage arithmetic.

## Divergences and the ksh ruling (D-139)

| Item | Row | ksh | prv | Ruling (ksh governs) |
|---|---|---|---|---|
| D1 | EVD-002583 | MATCH | CANNOT_CHECK | MATCH. Raw text preserved; "WATER USED" is not defined in the R6 documentation, so prv could not confirm the parser's `CONSUMED`. Set aside, not refuted. |
| D1 | EVD-011716 | MISMATCH | MATCH | MISMATCH. ksh: a recorded flag contradicts the source shading. prv: harmless over-flagging. |
| D1 | EVD-007472 | MISMATCH | MATCH | MISMATCH. ksh: food group incomplete. prv: food identity is right. |
| D3 | R011207 hot sauce qty | DISAGREE | AGREE | DISAGREE (inconsistent structure inside one sentence; prv: optional item) |
| D3 | R003456 last_process | DISAGREE | AGREE | DISAGREE |
| D3 | FC484761 stew last_process | DISAGREE | AGREE | DISAGREE |
| D3 | FC155520 solids qty | AGREE | CANNOT_CHECK | AGREE |
| D5 | 9 of 16 cells | see D5 file | see D5 file | ksh in all 9 |
| Proposal | all 9 rows | SLOT_LABEL (8) or DUPLICATE (1) | NOT_A_CHOICE (5) or REAL_CHOICE (4) | ksh in all 9 |

The proposal packet is the set of rows on which the two personas diverged by construction (`agree = NO` in
`ai_dual_verdicts_72b_v3_D085.csv`). Fresh pass on 23 Nov: all 9 quotes were found verbatim in the local Wikibooks text.
The governing verdict is unchanged on all 9 from the 16 Nov record; prv changed on two rows (V3-003 and V3-004 from
REAL_CHOICE to NOT_A_CHOICE), so that the three identical parsley-or-cilantro garnish rows and the serving-accompaniment
rows are read the same way. Both are listed in the CSV (`changed_vs_16Nov_prv`). As D-139 records, choosing ksh fixes what
may be claimed: the proposals may be called well-formed, not consequential; prv's objection is set aside, not refuted.

## Not checked, and what stays open

- The 13 Phenol-Explorer rows were checked against the locally cached Phenol-Explorer 3.6 page, a secondary
  aggregator. The original papers are not held locally; that check is CANNOT_CHECK for all 13 (column
  `underlying_paper_check`) and is not counted in the row verdicts above.
- The 14 USDA rows were checked against `retn06.txt` and, for food-group names, the SR Legacy
  `food_category.csv`; whether an R6 factor is analytical or imputed is not stated in the file and was not assessed.
- D3 audits the gold's final state fields against the recipe text; the compiler's own predicted trace is shown only as
  context (`compiler_trace_vs_gold`). The gold is AI-drafted and author-accepted, not independent.
- D5 reran nothing; no accuracy claim is made for any answer.
- Two personas of one model are not inter-rater evidence. The agreement rates here must not be quoted as reliability.
- Unchanged by this work: the ledger still records 0 human-verified rows (all ACTIVE rows tier E3, UNVERIFIED); the
  D1 requirement of at least 40 hand-verified literature rows is not met; the D3 gold is not independent; the D5
  chef/peer review is not performed; D-134 to D-137 still owe human sign-off.

## Sentences the report may use (exact)

- **D1.** "An AI-persona review (ksh/prv, D-085) checked 40 ledger rows against their primary source file (14 USDA R6, 13 Bognár, 13 Phenol-Explorer): 35 match, 5 mismatch, 0 could not be checked; none of the 5 is a wrong value or unit (4 concern an estimated-value flag, 1 a food-group label), and the 13 Phenol-Explorer rows were compared with the locally cached Phenol-Explorer page, not the original papers. This is not human verification, and no ledger row has been verified by a human."
- **D3.** "An AI-persona review (ksh/prv, D-085) re-read 10 of the 40 development-gold recipes (50 final state fields, 5 pilot_20 and 5 Food.com) against the recipe text: 44 fields agree and 6 disagree. The gold is AI-drafted and accepted by the authors, not independent, and this is not human verification."
- **D5.** "An AI-persona review (ksh/prv, D-085; the personas are not chefs) of the four showcase examples judged 16 aspects: 8 acceptable, 7 acceptable with reservation, 1 not acceptable (the USDA row fit of the sweet-potato example). This is not the chef/peer review named in the proposal, which was not performed."
- **Layer-1 proposals.** "An AI-persona review (ksh/prv, D-085) of the 9 proposal rows on which the two personas had diverged gives, with ksh governing, 8 well-formed alternative groups and 1 duplicate; it does not show that the proposals are correct or consequential, and it is not human verification."

## D5 v2 — final four presets (added 23 Nov, after the sweet-potato pick was dropped)

The v1 D5 record above (`AI_PERSONA_D5_peer_review.md`, sweet-potato set) is kept unchanged. The final presets were
reviewed in `AI_PERSONA_D5_peer_review_v2.md` (tomato pot, compare methods, pasta and vinegar, boil-then-fry), with the
same labels: `AI_DELEGATED_D085`, personas not chefs, ksh governing, not human verification.

| Item | n | ksh | prv | governing (ksh) |
|---|---|---|---|---|
| **D5 v2**, 4 presets x 4 aspects | 16 cells | 8 ACCEPTABLE · 8 WITH_RESERVATION · 0 NOT_ACCEPTABLE | 2 · 14 · 0 | **8 · 8 · 0** |

No cell is NOT_ACCEPTABLE. The personas differ on 8 cells (T1 A, C, D; T2 C, D; T4 A, B, C); ksh governs. Main findings:
the two saved pasta runs contradict each other on whether vinegar softens or firms pasta, and each carries a doubtful
starch or shape claim (cited state facts all match the trace: 8 of 9 and 6 of 6, the one miss being list formatting);
plain's "not ruined" is right and direct, so "plain missed" would not be supported (conditional NOT_ACCEPTABLE if the
pick says so); in the compare preset plain's direction flips across three saved runs while the USDA rows tie, and the
system's stated reason for declining is not the real one; the showcase files still list rice as pick 3, so the pasta
limits paragraph could not be checked and the pasta review rests on two saved runs. Nothing was repeated or edited.

**Sentence the report may use (v2).** "An AI-persona review (ksh/prv, D-085; the personas are not chefs) of the four final demo presets judged 16 aspects: 8 acceptable and 8 acceptable with reservation, none not acceptable. Its reservations include that the pasta advice contains cooking claims the system does not verify (its check covers cited state facts only) and that the two saved pasta runs disagree on one of them. This is not the chef/peer review named in the proposal, which was not performed, and it is not human verification."
