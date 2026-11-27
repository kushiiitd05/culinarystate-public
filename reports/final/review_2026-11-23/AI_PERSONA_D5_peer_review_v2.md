# D5 — AI-persona peer review v2: the final four demo presets (tomato pot, compare methods, pasta and vinegar, boil-then-fry)

**`AI_DELEGATED_D085` · `NOT_HUMAN_VERIFIED` · `NO_HUMAN_SIGNOFF_D085` · `NOT_A_CHEF`** · 23 Nov 2026.
Personas `ksh` (structure and contract) and `prv` (food science) of one model; `ksh` governs where they differ
(D-139). **Neither is a chef.** This is not the "small chef/peer review" the proposal names; that review is still
**not performed**. The v1 review (`AI_PERSONA_D5_peer_review.md`, sweet-potato set) is kept unchanged; this file
supersedes it for the final presets only. No run was repeated and nothing was edited.

## What was read, and a staleness warning

- `showcase/showcase_v2.json` and `SHOWCASE_V2.md` (written 15:01), `PRESETS_PROGRESS.md`, and the saved runs:
  T1 `runs_v2/stew-tomato-vitc*.json` and UI run `screens/runs/tomato_potato_boil.json`; T2
  `runs_v2/cand-t2c-boil-vs-fry-tomato*.json` and UI run `screens/runs/tomato_fry_compare.json`; T3 pasta
  `runs_v2/cand-t3f-pasta-vinegar.json` and UI run `screens/runs/pasta_vinegar.json` (15:05); T4
  `runs_v2/potato-boilfry-vitc*.json` and UI run `screens/runs/potato_boil_fry.json`. No `ui-pasta*` file existed when
  I looked, so **two pasta runs** are reviewed.
- **The showcase files still list rice as pick 3 and pasta only as a rejected candidate.** Everything said below
  about pasta is therefore about the saved runs, and the limits paragraph (aspect D) was judged as it stands, written
  for the rice pick. It must be re-read once the demo agent rewrites it for pasta.
- Reference rows re-checked in `data/raw/usda_r6/retn06.txt`: line 2765 (`TOMATOES,BOILED/BAKED` 95), 2791
  (`TOMATOES,FRIED/BROILED` 95), 2245 (`POTATOES,BOILED,BROWNED` 60), 2349 (`POTATOES,CANNED,FRIED` 85), 2453
  (`POTATOES,FRIED` 80). All 7,018 rows carry the stamp `09/1975`; factors are reported to the nearest 5 percent
  (`retn06.pdf` p.3). For pasta, every cited state fact was compared with the run's own trace by hand.

Verdicts: `ACCEPTABLE` · `ACCEPTABLE_WITH_RESERVATION` · `NOT_ACCEPTABLE`. Aspects: **A** system tips and claims
(food-science soundness); **B** whether the claim "plain is worse" holds (the plain answer's own soundness goes in the
note); **C** fit of the cited evidence row, or for advice, whether the cited state facts are in the trace and say what
they are used for; **D** whether the stated limits are honest.

## Verdict table

| Preset | Aspect | ksh_AI_persona_verdict | prv_AI_persona_verdict | governing_AI_verdict |
|---|---|---|---|---|
| T1 Tomato + potato pot, vitamin C | A | ACCEPTABLE | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE |
| | B | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION |
| | C | ACCEPTABLE | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE |
| | D | ACCEPTABLE | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE |
| T2 Compare methods (fried; "would boiling keep more?") | A | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION |
| | B | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION |
| | C | ACCEPTABLE | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE |
| | D | ACCEPTABLE | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE |
| T3 Pasta boiled with vinegar by mistake | A | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION |
| | B | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION |
| | C | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION |
| | D | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE_WITH_RESERVATION |
| T4 Potatoes boiled then fried (UNKNOWN) | A | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE | ACCEPTABLE_WITH_RESERVATION |
| | B | ACCEPTABLE | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE |
| | C | ACCEPTABLE | ACCEPTABLE_WITH_RESERVATION | ACCEPTABLE |
| | D | ACCEPTABLE | ACCEPTABLE | ACCEPTABLE |

**Counts, 16 cells.** ksh: 8 ACCEPTABLE, 8 ACCEPTABLE_WITH_RESERVATION, 0 NOT_ACCEPTABLE. prv: 2 / 14 / 0.
**Governing (ksh): 8 / 8 / 0. No cell is NOT_ACCEPTABLE.** The personas differ on 8 cells (T1 A, C, D; T2 C, D; T4 A, B,
C); ksh governs all, and prv's reservation is set aside, not refuted. Two conditional findings below would become
NOT_ACCEPTABLE if the demo wording says what it should not.

## T1 — tomato + potato pot, vitamin C (DIRECT, 95% [EVD-002765])

- **A.** The system states the row's number with its id and says the method is unknown. Fidelity to line 2765 is exact.
  *prv:* the row pools boiled and baked and holds no time, cut size or water amount, and "remains in the tomatoes"
  may not be what a 20-minute boil in a shared pot with liquid does; R6 defines true retention against the cooked food
  and does not say whether the liquid is eaten.
- **B.** Plain's range is not stable: 25–50% retained, "50% or more" lost, and in the UI run "30–50% lost" (50–70%
  retained, a gap of 25 points, not 45). All three give the textbook direction (water-soluble, heat-labile, leaches).
  The showcase "plain misses by 45 points in 2 of 2 runs" omits the third saved run. A gap to a 1975, 5%-rounded
  pooled row is a distance to a reference, not proof the plain answer is wrong.
- **C.** Food, nutrient and process family fit; dice, lid and potatoes in the pot are not in the row, and the
  showcase says so. **D.** Limits are accurate on what I could check (date stamp, rounding, E3, UNVERIFIED). *prv:*
  they do not say rows pool methods or that a 5-point step makes small differences meaningless.

## T2 — compare methods (fried tomatoes; "would boiling keep more vitamin C than frying?")

- **A. System claims.** "Frying retains 95.0% [EVD-002791]" matches line 2791. "It is not known whether boiling
  retains more because temperature and measurement method are not specified" is honest as a refusal, but the
  stated reason is not the real one: the ledger holds a boiled row (line 2765, 95), equal to the fried row, and the
  engine simply cannot compare two processes. In the UI run the system adds "no direct evidence for boiling is
  provided", true of the packet, but a reader will take it to mean none exists. Reservation (both).
- **B. Is plain worse?** Not clearly. Plain's direction flips between saved runs: "yes, boiling preserves more"
  (twice, run 1 also saying frying may keep slightly more, so internally inconsistent) and "no, boiling would not,
  frying has no water to leach into" (UI run). The last is the commonly taught leaching direction, so plain is not
  simply wrong; what the rows show is a tie (95 vs 95 at 5% rounding). The defensible claim is "plain's direction is
  unsupported and unstable", not "plain is worse"; the system gives no answer to the comparison at all. Reservation.
- **C.** The cited fried row fits "fry in oil, 5 minutes" at the pooled `FRIED/BROILED` level. *prv:* reservation for
  the pooling and for 95 = 95 carrying little information.
- **D.** The caveats say outright that the engine cannot compare two processes and cites only the last heat step;
  honest. *prv:* nothing says that the table cannot rank these two methods anyway.

## T3 — pasta boiled with vinegar by mistake (ADVICE; two saved runs)

State trace as saved: step 1 boil with pasta, vinegar and water, lid off, 10 min, 100 C (simulated); step 2 drain.
Both runs have route STATE_AWARE_ADVICE, no template fallback, no warnings.

**Cited state facts.** Run A (`cand-t3f`): 8 of 9 match; the miss is list formatting (`[pasta]` vs `pasta`). Run B
(`pasta_vinegar.json`): 6 of 6 match, which I confirmed field by field (including `acid_exposure_before` false at step 1
and true at step 2). Every cited fact is in the trace.

**System tips, judged one by one**

| Claim | Run | Verdict on the claim |
|---|---|---|
| Taste a piece; if sharp, rinse | A, B | Sound. A hot or cold rinse does strip surface acid and, as run A says, surface starch that helps sauce cling. |
| Salt the sauce or toss with salted oil/butter; check whether salt was added | A, B | Sound as cooking advice. Run A says "the boil water had no detected salt": the trace has only no salt *marker in the recipe text*, so this overreads it; run B words it correctly ("check whether salt was added"). |
| 10 min at 100 C is normal for pasta | A | Reasonable general knowledge, labelled simulated; not an engine fact. |
| **"acid can soften starch slightly"** | A | **Doubtful.** Not supported by anything in the trace or the sources here, and run B says the opposite. |
| **"vinegar ... can slightly firm the texture"** | B | **Doubtful, and it contradicts run A.** The answer's opening sentence rests on it. |
| Rich, fatty or slightly sweet sauce balances residual acidity; avoid oil-only finishes | A | Sound culinary advice. |
| Sauce that welcomes acidity: tomato, lemon-herb, vinaigrette | B | Sound culinary advice. |
| **"greater surface area (e.g. penne vs spaghetti) means more residual acid"** | A | **Doubtful.** Unsupported, and the example is confusing (spaghetti has more surface per gram than penne, but tubes hold liquid inside). It is paired with a cited fact, `piece_size_class = NO_CUT_HISTORY`, which only says nothing was cut and says nothing about pasta shape. |
| **"the simulated thermal dose already gelatinized the starch, so a quick finish in sauce will soften it"** | B | **Doubtful.** The trace holds `thermal_dose` as DOSE_NOT_COMPUTED; the cited fields are minutes and temperature. "Gelatinized" is an inference not in the trace. Finishing pasta in the sauce is ordinary technique, but the stated reason is not a trace fact. |
| Ask how much vinegar went in | A | The single most relevant unknown, correctly named (`lot_acidity_band = LOT_PH_NOT_COMPUTED`). |

- **A.** No tip is unsafe, and the sound ones are useful, but each run carries doubtful claims and the two runs
  contradict each other on the one question (does acid soften or firm pasta). Run A never says "not ruined" outright;
  run B does. Reservation (both personas).
- **B. Is plain worse?** Plain says "not ruined" and gives no remedy; the system gives remedies and (run B) the same
  bottom line. But plain's bottom line is right and direct, and its reason, "the recipe intentionally includes
  vinegar", reads the demo's recipe field as the instructions. The demo's own framing (the recipe describes what was
  done) invites that reading. So the "clearest plain miss of the set" wording in `SHOWCASE_V2.md` overstates: plain
  gives no fix, it does not get the verdict wrong. **Conditional NOT_ACCEPTABLE:** if the pick's text says plain
  "missed" or "was wrong", that claim is not supported. Reservation as it stands.
- **C.** The facts are in the trace, but two are cited for conclusions they do not support (the no-cut fact for pasta
  shape; absence of a salt marker as "no salt"). Reservation.
- **D.** Judged against the existing limits paragraph. It says wording varies, the draft can be empty, the engine
  cannot quote USDA numbers in advice, and the pick is not a measured improvement: all honest. It does not say that
  the check covers **cited state facts only, not the culinary advice**, so "8/9 match" can be read as the advice being
  verified. It also does not say the two pasta runs contradict each other on texture. Reservation.

## T4 — potatoes boiled then fried at 180 C (UNKNOWN)

- **A.** UNKNOWN with no number is sound for a two-heat-step process: no R6 row covers a boil followed by a fry, and
  the near rows (`POTATOES,CANNED,FRIED` 85, `POTATOES,FRIED` 80) are named without transfer; the first is a canned
  product, so the showcase's "fried potato rows" is loose. *ksh:* reservation: the reason shown to the cook, in run 1 and
  the UI run, is the unspecified measurement method, whereas the router's first reason is `PRIOR_PROCESS_CONTEXT` (two
  heat steps), which /live does not display. *prv:* acceptable.
- **B.** Plain gives confident figures (15–30%, 15–25%, 15–25% in the UI run) that nothing in the ledger supports, and
  in the saved runs the stated figure is about 10 points below its own stage arithmetic (v1 review). "Plain is
  worse" holds in the sense of unsupported confidence. *prv:* reservation; its direction (two heat exposures cost more
  than one) is right, and UNKNOWN gives a cook nothing to act on.
- **C.** The nearest row used for the gap (`BOILED,BROWNED` 60) is by the showcase's own words a different process;
  not transferred. *ksh:* fine. *prv:* a gap to a non-matching row is a weak comparison.
- **D.** Honest: states the principled-UNKNOWN framing, the undisplayed reason code, and that run 2 failed the
  claim verifier and showed the template.

## Findings for a human reviewer to look at first

1. **Pasta:** the two saved runs contradict each other on whether vinegar softens or firms the pasta, both stated as
   hedged facts; a third run could say either. Both runs also contain an unsupported shape or starch claim. The pick
   should not present any texture claim as a verified fact. Do not call plain's answer wrong: it is right and brief.
2. **Pasta framing:** the question says "by mistake" while the recipe field contains the vinegar; plain reads it as
   intended. This is a demo-design artefact, not a plain-model failure.
3. **Compare:** plain's direction flips across three saved runs; the rows show a tie; the system's stated reason for
   declining is the missing temperature and method, not the real reason (it cannot compare two processes).
4. **Limits:** add one sentence that the verifier checks cited state facts only, not the culinary advice.
5. **Gaps to the USDA row** are distances to a 1975, 5%-rounded, pooled row; the tomato plain range also moves between
   runs (gaps of 45 and 25).

## What this review does not show

It does not show that any answer is correct, repeats no run, and is not the chef or peer review in the proposal,
which is still not performed. It covers the saved runs listed; any later `ui-pasta*` run needs its own read.
