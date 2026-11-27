# D5 — AI-persona peer review of the four demo examples (showcase v2)

**`AI_DELEGATED_D085` · `NOT_HUMAN_VERIFIED` · `NO_HUMAN_SIGNOFF_D085` · `NOT_A_CHEF`** · 23 Nov 2026.
Personas `ksh` (structure and contract: does the answer, the row and the limits say what they claim, consistently) and
`prv` (food science: does it make sense for the food) of one model, D-085; `ksh` governs where they differ (D-139).
**Neither is a chef.** This is not the "small chef/peer review" the proposal names; that review is still **not
performed**. The two personas are not independent raters and no agreement figure here is evidence of anything.

**What was read.** `reports/final/showcase/showcase_v2.json`, `SHOWCASE_V2.md`, the primary file
`data/raw/usda_r6/retn06.txt` and its documentation `retn06.pdf`, and the ledger rows named. No run was repeated (no
live model calls, no network). Lines checked in `retn06.txt`: 2765, 2791, 2583, 2609, 2635, 2687 (the six demo evidence
ids, all matching the ledger; see `AI_PERSONA_D1_40rows.csv`), plus 2245, 2349 and 2453 (pick 4) and 2115 (the dropped
baked-potato pick). No scientific number is introduced here that is not in those files.

Verdicts: `ACCEPTABLE` · `ACCEPTABLE_WITH_RESERVATION` · `NOT_ACCEPTABLE`. A reservation means "usable, with this said
beside it". Gap figures in the showcase are distances to a USDA row, not measures of who is right.

## Verdict table

| Example | Aspect | ksh_AI_persona_verdict | prv_AI_persona_verdict | governing_AI_verdict |
|---|---|---|---|---|
| 1 Tomatoes + potatoes boiled together | A system answer | ACCEPTABLE | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE |
| | B plain answer | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION |
| | C USDA row fit | ACCEPTABLE | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE |
| | D stated limits | ACCEPTABLE | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE |
| 2 Tomatoes sliced and fried | A system answer | ACCEPTABLE | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE |
| | B plain answer | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION |
| | C USDA row fit | ACCEPTABLE | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE |
| | D stated limits | ACCEPTABLE | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE |
| 3 Sweet potatoes peeled and boiled | A system answer | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION |
| | B plain answer | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION |
| | C USDA row fit | NOT_ACCEPTABLE | ACCEPTABLE_WITH_RESERVATION | NOT_ACCEPTABLE |
| | D stated limits | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION |
| 4 Potatoes boiled then fried (UNKNOWN) | A system answer | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE | ACCEPTABLE_WITH_RESERVATION |
| | B plain answer | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION |
| | C USDA row fit | ACCEPTABLE | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE |
| | D stated limits | ACCEPTABLE | ACCEPTABLE | ACCEPTABLE |

Counts over the 16 cells. **ksh:** 8 ACCEPTABLE, 7 ACCEPTABLE_WITH_RESERVATION, 1 NOT_ACCEPTABLE. **prv:** 2
ACCEPTABLE, 14 ACCEPTABLE_WITH_RESERVATION, 0 NOT_ACCEPTABLE. **Governing (ksh):** 8 / 7 / 1. The personas differ on 9 of
16 cells (examples 1A, 1C, 1D, 2A, 2C, 2D, 3C, 4A, 4C); in every case `ksh` governs, and prv's reservation is set
aside, not refuted. The pattern is the same as in D-139: ksh judges whether the structure holds, prv whether the food
makes sense, and prv is the more cautious.

## Example 1 — tomatoes + potatoes boiled together, lid on (DIRECT, 95% [EVD-002765])

- **A system answer.** The answer states the USDA figure with its evidence id and says the measurement method is not
  known. It names tomatoes, the food the question asks about, not the potatoes. *ksh:* consistent with the row
  (`retn06.txt` line 2765, `TOMATOES,BOILED/BAKED`, 95). *prv:* reservation. The row pools boiled and baked tomatoes and
  carries no cooking time, cut size or amount of water; diced tomatoes boiled 20 minutes in a pot are a harder case than
  the row's wording suggests. Vitamin C is water-soluble and heat-labile, so water contact matters, and R6 defines
  retention against the cooked food (`retn06.pdf` p.1) without saying whether the cooking liquid is eaten.
- **B plain answer.** Run 1 says 25–50% retained, run 2 says "50% or more" lost, i.e. at most 50% retained. *Both:* the
  direction (heat and leaching cost vitamin C) is ordinary food science; the magnitude is unsupported and moves between
  runs, so it is a guess, not a reference.
- **C row fit.** Food, nutrient and process family fit. The row is a pooled `BOILED/BAKED` category; dice, lid and
  potatoes in the same pot are not in it. The showcase says so ("do not change which row is chosen"). *ksh:* acceptable
  because the match is stated. *prv:* reservation for the pooling.
- **D stated limits.** Accurate on every point I could check: 1975 date stamp (all 7,018 rows of `retn06.txt` carry
  `09/1975`), rounding to 5% (`retn06.pdf` p.3), tier E3 and UNVERIFIED (ledger). *prv:* the limits do not say that rows
  pool methods or that a 5-point rounding step makes differences of 5 meaningless.

## Example 2 — tomatoes sliced and fried in oil, 5 min (DIRECT, 95% [EVD-002791])

- **A system answer.** Cited, short, and says temperature and method are unknown. *ksh:* matches line 2791
  (`TOMATOES,FRIED/BROILED`, 95). *prv:* reservation. Boiled/baked and fried/broiled tomatoes both read 95, so this
  table does not separate boiling from frying for tomato vitamin C; the system is not wrong, but the number carries
  less information than its precision suggests.
- **B plain answer.** 70–80% in run 1, 50–70% in run 2: the plain model's own range moved by 20 points between runs.
  *Both:* plausible direction, unstable magnitude. The showcase says this itself.
- **C row fit.** Fried or broiled, no oil, time or temperature in the row. *ksh:* fits what the row records. *prv:*
  reservation for the pooled category.
- **D stated limits.** Same reading as example 1.

## Example 3 — sweet potatoes peeled and boiled in water, 20 min (DIRECT, four rows, 75–80%)

- **A system answer.** Cites four rows: `BLD(PARED)WATER USED` 80, `BOILED (PARED)DRAINED` 75, `BOILED IN SKIN` 75, `CKD FROM
  FRZN,BOILED` 75 (lines 2583, 2609, 2635, 2687, all confirmed). The spread, 75–80%, is the same whether or not the two
  non-fitting rows are included, so the figure a reader takes away is not distorted. *Both:* reservation, because two of
  the four rows are cited as support although they do not describe this recipe.
- **B plain answer.** "Destroys 50–70%" in both runs. Run 1 adds that keeping the skin "preserves significantly more".
  The USDA rows do not show that: `BOILED IN SKIN` and `BOILED (PARED)DRAINED` are both 75. *Both:* the skin claim
  is not supported by the reference the showcase itself uses.
- **C row fit — the main finding of this review.** The recipe says "Peel the sweet potatoes". `BOILED IN SKIN`
  contradicts it. `CKD FROM FRZN` is a commercially frozen product cooked from frozen, which a peeled fresh sweet
  potato is not. So two of four rows are a mismatch, not an unknown. *ksh:* NOT_ACCEPTABLE, because a row that
  contradicts a stated condition is not "unknown is not a mismatch" territory. *prv:* reservation only, because the
  figure comes out at 75–80% either way. Governing: **NOT_ACCEPTABLE** for the row fit. The same issue was already
  noted for the earlier showcase (`KSH_VERDICTS_AUDIT.md`, S9).
- **D stated limits.** The Limits paragraph is honest ("peel ... do not change which USDA evidence row is chosen").
  But the pick-level sentence "The recipe does not say whether the sweet potatoes are drained or kept in their
  skins" is contradicted by the recipe text, which says peeled; the sentence should read "does not say whether the
  water is drained". Reservation for that sentence.
- **Demo risk (already stated, not a verdict).** Run 2 used the template text, which prints "route is frozen due to
  domain unknown ..." while the route is DIRECT; a cook reading that would be confused.

## Example 4 — potatoes boiled 10 min then fried at 180 C, 8 min (UNKNOWN)

- **A system answer.** Declining to give a number for a two-heat-step process is sound: no R6 row covers a boil
  followed by a fry, and the system names near rows without transferring their numbers. *prv:* ACCEPTABLE. *ksh:*
  reservation: the reason the cook is shown in run 1 ("measurement method/platform is unspecified") is not the reason
  the router gives (`PRIOR_PROCESS_CONTEXT`, the two heat steps), so the visible explanation points at a different
  gap than the one that actually decides the route. Run 2 does print the `MEAS_HAS_3_ROWS_PE_METHOD_NULL` code.
- **B plain answer.** Confident ranges (15–30%, 15–25%) that do not follow from the answer's own stages. Run 1: boiling
  leaves 30–50%, frying then removes a further 20–40% of what is left, which leaves 18–40%, not 15–30%. Run 2: boiling
  leaves 50–70%, frying removes about half, which leaves about 25–35%, not 15–25%. Both stated ranges are about
  10 points lower than their own arithmetic. It also assumes deep-frying where the recipe says frying in oil. *Both:*
  reservation; direction right (two heat exposures cost more than one), number not supported.
- **C row fit.** The nearest row used for the gap, `POTATOES,BOILED,BROWNED` (line 2245, 60), is by the showcase's own
  words not the same process, so a "gap" to it is a weak comparison. The two near evidence ids are
  `POTATOES,CANNED,FRIED` 85 (EVD-002349, line 2349) and `POTATOES,FRIED` 80 (EVD-002453, line 2453); the first is a
  canned product, so "fried potato rows" in the showcase is loose wording. The system rightly does not transfer either
  number. *ksh:* acceptable; *prv:* reservation for using a non-matching row as the reference.
- **D stated limits.** Both: acceptable. The principled-UNKNOWN framing, the unshown reason code and the demo risk
  (run 2 failed the claim verifier) are all stated.

## Findings in one place (for a human reviewer to look at first)

1. **Example 3:** two of the four cited rows contradict the recipe (skin on; cooked from frozen); the pick-level
   narrative says the recipe does not mention skins, but it says "peel".
2. **Examples 1 and 2:** the cited rows pool two methods each (`BOILED/BAKED`, `FRIED/BROILED`), both read 95, and R6
   rounds to 5%. The limits paragraph does not say this.
3. **Example 4:** the plain model's final ranges are about 10 points below its own stage arithmetic; and the reason
   shown in run 1 is not the router's reason.
4. **Reading "clear win".** A gap to a 1975-dated, 5%-rounded database row is a distance to a reference, not evidence
   that the plain answer is wrong or the system is right. For stews and soups the reference and the plain answer may be
   measuring different things (food only, or food and liquid).

## What this review does not show

It does not show that any answer is correct; it does not repeat or extend any run; the chef and peer review in the
proposal is still not performed; nothing here is signed by or attributed to a person.
