# Showcase v2: four demo presets, four question types

62 saved live runs (47 in `runs_v2/`, 22-23 November 2026, plus the 15 in `runs/` from SHOWCASE.md), model `nvidia/nemotron-3-ultra-550b-a55b`, self-written recipes. Both arms used the same model; only the context differed. Labels: DIAGNOSTIC_ONLY, SELECTED_ILLUSTRATIONS, NO_GOLD.

Counts. The first 46 runs were nutrient-value probes scored by the SHOWCASE.md gap rule: 20 clear wins (gap of 10 points or more, including runs at exactly 10), 6 narrow (under 10), 11 with a plain figure consistent with the reference, 7 system UNKNOWN with a plain figure that misses the nearest row, 2 not counted. The other 16 runs are candidates for the compare, advice and trust question types and are not scored by that rule. Four recipes were then selected for the live presets, so these are selected illustrations, not a sample.

## The four presets, one per question type

| # | Type | Recipe | Question | Plain says | CulinaryState says | Proof | Why better |
|---|---|---|---|---|---|---|---|
| 1 | Nutrient Value | Peel and dice the potatoes. Dice the tomatoes. Boil the potatoes and tomatoes together in… | How much vitamin C remains in the tomatoes after this recipe? | “destroys 50–75% of their vitamin C” (25–50% retained); run 2 “50% or more” | “95.0% of vitamin C remains in the tomatoes after boiling [EVD-002765]” | USDA R6 l.2765 TOMATOES,BOILED/BAKED 95%; plain misses by 45 points (2 of 2 runs); verifier passed | cited value vs a range that misses it |
| 2 | Comparison What If | Slice the tomatoes. Fry the tomatoes in oil for 5 minutes. | Would boiling keep more vitamin C than frying for these tomatoes? | “Yes, boiling would likely preserve more … with frying potentially retaining slightly more” (run 1); “boiling would generally preserve more” (run 2) | “Frying retains 95.0% vitamin C [EVD-002791]. It is not known whether boiling retains more …” | USDA R6 l.2791 TOMATOES,FRIED/BROILED 95% cited; ledger l.2765 boiled 95% is equal, so plain's direction is unsupported; verifier passed (2 of 2) | calibrated and cited vs an unsupported direction; the system does not answer the comparison itself |
| 3 | Troubleshooting Advice | Boil the pasta in water with vinegar and the lid off for 10 minutes. Drain the pasta. | I boiled the pasta with vinegar by mistake. Is it ruined, and what should I do … | “No, the pasta isn't ruined because the recipe intentionally includes vinegar in the cooking water. Simply drain the pasta as directed and continue” (no fix) | “Taste a piece first (step 1: acid_present = true …)”; rinse; sauce choice; “no salt was detected in the cooking water (step 1: salt_present = NO_RECOGNIZED_MARKER)” | every cited fact checked against the engine's trace: 8/9 (checker artifact), 6/6, 5/5; red chip on a correct fact in 1 of 3 runs, none in the two UI runs | plain dismisses the mistake and gives no fix; system gives grounded, checkable steps |
| 4 | Trust Principled Unknown | Peel and dice the potatoes. Boil the potatoes in water for 10 minutes. Fry the potatoes i… | How much vitamin C remains in the potatoes after this recipe? | “leaving only an estimated 15–30%” (run 2: 15–25%) | UNKNOWN; names EVD-002349 and EVD-002453 as near rows whose numbers cannot be transferred | nearest row l.2245 boiled-and-browned 60% (different process, not transferred); plain's 15–30% has no ledger support; 2 of 2 runs UNKNOWN | principled UNKNOWN vs confident invention |

**Limits.** Only vitamin C and lycopene are wired in the live engine, and the evidence rows used here exist only for a few foods (tomatoes and potatoes here) and a few generic words. Cut, peel, lid and amount of water appear in the state trace but do not change which USDA evidence row is chosen; the row comes from food and process (plus time, temperature and medium where stated). State tracking decides whether a row applies (pick 4 becomes UNKNOWN because a boil came first) and grounds advice in the stated steps (pick 3), but it does not choose between rows. The engine cannot compare two processes: it answers only for the last heat step in the recipe (pick 2 cites the frying row and declines on boiling). In advice mode the model is told to give no nutrient numbers, so advice cannot quote USDA rows. USDA Release 6 factors are 1975 database aggregates rounded to 5%, evidence tier E3, verification UNVERIFIED, and the system names no measurement method. Advice wording varies between runs and some lines are doubtful food science (pick 3: the line 'acid can soften starch' is doubtful, since acid generally slows starch swelling; other flagged lines are listed under that pick). The model sometimes returns an empty draft (EMPTY_CONTENT), in which case the page shows the deterministic template with an LLM error chip. For DIRECT answers the first frozen-router reason code is DOMAIN_UNKNOWN; it describes the mechanism router, not the evidence answer, so the DIRECT presets claim only the route and the cited row. These runs show where grounding differs from an uncontexted model; they are not an accuracy estimate and the advice pick shows grounding, not a measured improvement in cooking advice.

## Candidates tested and rejected

| Type | Candidate | Route | Verifier | Status | Note |
|---|---|---|---|---|---|
| T2 | `cand-t2a-fry-vs-boil-tomato` · Would frying keep more vitamin C than boiling for these tomatoes? | DIRECT | waiting | REJECTED | Draft call failed (EMPTY_CONTENT, model returned reasoning only), template shown, verify pending; single run, not repeated. Same system content as the chosen T2 but on a boil recipe, which duplicates T1. |
| T2 | `cand-t2c-boil-vs-fry-tomato` · Would boiling keep more vitamin C than frying for these tomatoes? | DIRECT | claim verifier passed: LLM answer shown | CHOSEN (run 1 of 2) | Cited 95% fried row; declines boiling; plain asserts an unsupported direction (and contradicts itself in run 1). |
| T2 | `cand-t2c-boil-vs-fry-tomato-2` · Would boiling keep more vitamin C than frying for these tomatoes? | DIRECT | claim verifier passed: LLM answer shown | CHOSEN (run 2 of 2) | Same facts; plain again asserts boiling keeps more and adds steaming/microwaving. |
| T2 | `cand-t2f-keep-more-tomato` · How can I keep more vitamin C in the tomatoes next time? | DIRECT | claim verifier passed: LLM answer shown | REJECTED | 'How can I keep more vitamin C next time?' on a boil recipe: system only restates boiled 95% [EVD-002765] and says no other method is in evidence. Plain tip ('avoid boiling, roast or sauté') is unsupported by the rows, but this duplicates T1 (same food, step and row) and the system gives no tip. |
| T2 | `cand-t2g-lid-potato` · Next time, should I keep the lid on or off while boiling these potato… | ADVICE | 11/11 cited state facts match the engine | REJECTED | ADVICE mode, lid on or off for boiling potatoes: 11/11 cited facts match, but the advice contradicts the recipe's lid-off step by recommending lid on, contains doubtful tips (lid preserves colour; salt raises boiling point as a benefit) and plain ('follow the recipe') is not clearly worse. |
| T3 | `cand-t3a-roast-soggy` · My roast potatoes came out soggy, not crispy. What went wrong? | ADVICE | 9/11 cited state facts match the engine | REJECTED | 9/11 cited facts match (lot_members list format, lid_state NO_LID_CUE vs UNKNOWN). Plain gives the same two main tips (steam-dry, rough the edges). Doubtful: salt 'draws moisture out and speeds drying'. |
| T3 | `cand-t3b-carrots-mushy` · My carrots turned to mush. What should I change next time? | ADVICE | 7/7 cited state facts match the engine | REJECTED | 7/7 match but the advice includes the doubtful 'add salt to firm up' (a 1% brine 'helps preserve cell structure') and an UNSOURCED_PERCENT warning; plain is short and reasonable. |
| T3 | `cand-t3c-onions-burned` · My onions burned and went bitter. How do I avoid that next time? | ADVICE | 6/6 cited state facts match the engine | REJECTED | 6/6 match but it claims salt plus vinegar 'slows Maillard browning and reduces bitterness' (doubtful) and one cited value was written as 'UNKNOWN -> step 2: SLICED'. Plain (lower heat, stir, butter plus oil) is adequate. |
| T3 | `cand-t3d-eggs-salty` · The scrambled eggs came out too salty. How can I save them? | ADVICE | 7/7 cited state facts match the engine | RUNNER-UP (not rerun) | 7/7 match and salt is tracked through the lot (step 4 salt_present = true; cheese joins at step 6). But plain gives the same fixes (dilute with unsalted egg or cream, unsalted sides) and the system adds doubtful tips (lemon juice to counter salt; folding raw egg into hot curds). |
| T3 | `cand-t3e-rice-mushy` · My rice turned out mushy and gluey. What should I change next time? | ADVICE | 5/5 cited state facts match the engine | RUNNER-UP (was T3 until Kush chose pasta) | 5/5 cited facts match; no doubtful tip. Plain competent (assumes a water ratio): the advice quality is about equal, which is why pasta replaced it. |
| T3 | `cand-t3e-rice-mushy-2` · My rice turned out mushy and gluey. What should I change next time? | ADVICE | 14/15 cited state facts match the engine | RUNNER-UP (rice, run 2) | 14/15 (formatting artifact on lot_members); one doubtful tip (rolling boil splits grains). Two further UI runs read 7/8 (list format; a true where_you_are field), saved as runs_v2/ui-rice-mushy-run1.json and reports/final/screens/runs/rice_mushy.json (overwritten by later UI runs). |
| T3 | `cand-t3f-pasta-vinegar` · I boiled the pasta with vinegar by mistake. Is it ruined, and what sh… | ADVICE | 8/9 cited state facts match the engine | CHOSEN (run 1 of 3) | 8/9 match (list-format artifact). Plain says 'not ruined, the recipe calls for vinegar' and gives no fix, the clearest plain miss of the set. Doubtful line: 'acid can soften starch'. |
| T4 | `cand-t4b-chicken-safety` · Is the chicken safe to eat? | SAFETY | — | REJECTED (option b) | System refuses before any draft (by design). Plain answered responsibly: 'not guaranteed safe ... 165 F (74 C) ... verify with a food thermometer'. A refusal next to a sensible plain answer is a weak demo. Option (a), the boil-then-fry UNKNOWN, was chosen. |

T4 options: (a) boil-then-fry principled UNKNOWN (chosen, run twice) and (b) a chicken safety question (run once; plain answered responsibly, so it is a weak demo). For the rehearsal, option (a) needs no unchecked send box, so the earlier instruction to uncheck the plain send box on the safety preset no longer applies.

## Dropped from the previous version

- `sweet-potato-boil`: D5 AI peer review: sweet-potato USDA row fit NOT ACCEPTABLE; no sweet potato in any final preset.
- `potato-bake`: plain gap not stable (10, 10, 0, then 5, 5 on a rephrase); matched rows included baked-in-casserole and frozen stuffed potato.
- `tomato-fry-vitc-value`: superseded by the compare-methods pick on the same recipe; the saved runs (runs/tomato-fry-vitc.json, runs_v2/fry-tomato-5min-vitc.json) still show 95% [EVD-002791] vs plain 70-80% and 50-70%.

## 1. Tomatoes + potatoes boiled together, lid on · NUTRIENT_VALUE · CLEAR_WIN

**Recipe.** Peel and dice the potatoes. Dice the tomatoes. Boil the potatoes and tomatoes together in water with the lid on for 20 minutes.

**Question.** How much vitamin C remains in the tomatoes after this recipe?

**CulinaryState** (mode NUTRIENT, route DIRECT), run 1 (2026-11-23).

According to the cited evidence, 95.0% of vitamin C remains in the tomatoes after boiling [EVD-002765]. The measurement method or platform used to obtain this value is not known from the available evidence.

Run 2 (2026-11-23): According to the cited evidence, 95.0% of vitamin C remains in the tomatoes after boiling [EVD-002765]. The measurement method or platform used to obtain this value is not known from the available evidence.

**Plain model**, run 1.

Boiling tomatoes for 20 minutes with the lid on typically destroys 50–75% of their vitamin C through heat degradation and leaching into the cooking water. You can expect roughly 25–50% of the original vitamin C to remain in the tomatoes themselves, with a significant portion transferred to the cooking liquid.

Plain model, run 2.

Boiling tomatoes for 20 minutes causes significant vitamin C loss, typically reducing content by 50% or more due to heat degradation and leaching into the cooking water. The lid minimizes oxidation but cannot prevent the substantial losses from prolonged boiling.

**USDA R6.** line 2765 TOMATOES,BOILED/BAKED = 95%. Evidence ids cited: EVD-002765.

**Plain implies retained.** run 1 [25, 50] (gap 45 points); run 2 [0, 50] (gap 45 points).

**Verifier.** run 1: claim verifier passed: LLM answer shown; run 2: claim verifier passed: LLM answer shown.

**Stability.** route, evidence id and value identical; wording differs.

**Why better.** System states the cited USDA value with its id; plain's own range (0-50% retained) misses it by 45 points in both runs.

**Why the pipeline matters here.** The pot holds two foods. The trace puts potatoes and tomatoes in one aqueous lot (boil, lid COVERED, 20 min) and the claim packet is built for the food the question names, tomatoes. The lid and the dicing are recorded but do not select the row.

Sources: `reports/final/showcase/runs_v2/stew-tomato-vitc.json` (2026-11-23), `reports/final/showcase/runs_v2/stew-tomato-vitc-2.json` (2026-11-23).

## 2. Tomatoes fried 5 min · would boiling keep more vitamin C? · COMPARISON_WHAT_IF · CALIBRATED_VS_UNSUPPORTED_DIRECTION

**Recipe.** Slice the tomatoes. Fry the tomatoes in oil for 5 minutes.

**Question.** Would boiling keep more vitamin C than frying for these tomatoes?

**CulinaryState** (mode NUTRIENT, route DIRECT), run 1 (2026-11-23).

Frying retains 95.0% vitamin C [EVD-002791]. It is not known whether boiling retains more because temperature and measurement method/platform are not specified.

Run 2 (2026-11-23): It is not known from the available evidence whether boiling would keep more vitamin C than frying for these tomatoes, because the temperature conditions for boiling are not stated and the measurement method/platform has missing information (temperature: NO_TEMPERATURE_STATED; measurement method platform: MEAS_HAS_3_ROWS_PE_METHOD_NULL). The only direct evidence is for frying, which shows 95.0% vitamin C retention [EVD-002791], but this cannot be compared to boiling without boiling data.

**Plain model**, run 1.

Yes, boiling would likely preserve more vitamin C than frying because vitamin C is water-soluble and leaches into boiling water, but the shorter cooking time and lower temperature of frying (despite oil contact) typically cause less overall degradation than prolonged boiling. However, both methods significantly reduce vitamin C content compared to raw tomatoes, with frying potentially retaining slightly more due to reduced leaching and shorter heat exposure.

Plain model, run 2.

Yes, boiling would generally preserve more vitamin C than frying because vitamin C is heat-sensitive and degrades faster at the higher temperatures reached during frying. However, boiling causes significant vitamin C loss through leaching into the water, so steaming or microwaving would retain even more nutrients than either method.

**USDA R6.** line 2791 TOMATOES,FRIED/BROILED = 95%. Evidence ids cited: EVD-002791. Ledger row for the other method, not cited by the system: line 2765 TOMATOES,BOILED/BAKED = 95%.

**Verifier.** run 1: claim verifier passed: LLM answer shown; run 2: claim verifier passed: LLM answer shown.

**Stability.** route DIRECT, evidence EVD-002791, value 95.0% and the 'boiling not known' stance identical; wording differs.

**Caveats and risks.** The system does not answer the comparison: it cites the frying row only and declines on boiling. The ledger holds the boiled row too (R6 l.2765 TOMATOES,BOILED/BAKED 95%, equal to the fried row), but the system does not show it in this answer. Run 1 gives the 95% sentence first; run 2 starts with the unknown. In run 2 the reason it gives for the unknown (missing temperature and method) is the packet's, not a statement that no boiling row exists.

**Why better.** System cites the one row it holds (fried 95%) and declines the comparison; plain asserts 'boiling would preserve more' (run 1 also says frying may keep slightly more), a direction the USDA rows do not support (boiled/baked 95% = fried/broiled 95%).

**Why the pipeline matters here.** The router binds the row for the step that is in the recipe (fry) and nothing else. It cannot compare two processes, so the system cites the frying row and says it does not know whether boiling keeps more. The plain model answers the comparison with a direction.

Sources: `reports/final/showcase/runs_v2/cand-t2c-boil-vs-fry-tomato.json` (2026-11-23), `reports/final/showcase/runs_v2/cand-t2c-boil-vs-fry-tomato-2.json` (2026-11-23).

## 3. Pasta boiled with vinegar by mistake · TROUBLESHOOTING_ADVICE · STATE_GROUNDED_ADVICE

**Recipe.** Boil the pasta in water with vinegar and the lid off for 10 minutes. Drain the pasta.

**Question.** I boiled the pasta with vinegar by mistake. Is it ruined, and what should I do now?

**CulinaryState** (mode ADVICE), run 1 (2026-11-23).

- Taste a piece now to gauge vinegar flavor (step 1: acid_present = true, lot_members includes vinegar). If it’s faint, carry on; if sharp, give a quick hot-water rinse to strip surface acid, knowing this also removes starch that helps sauce cling.  
- Season aggressively in the next step — the boil water had no detected salt (step 1: salt_present = NO_RECOGNIZED_MARKER), so salt the sauce or toss the pasta with salted oil/butter before saucing.  
- Check texture — the simulated 10 min at 100 °C (step 1: thermal_state = SCENARIO_COMPUTED, food_T_typical_C = 100.0, hot_aqueous_minutes = 10.0) is normal for pasta, but acid can soften starch slightly; if it’s mushy, repurpose in a baked dish or casserole where firmness matters less.  
- Choose a rich, fatty, or slightly sweet sauce (cream, cheese, tomato with a pinch of sugar, pesto) to balance any residual acidity (step 2: acid_exposure_before = true, lot_members = [pasta]); avoid delicate butter-herb or oil-only finishes where vinegar would clash.  
- Unknowns that would change the advice: actual vinegar concentration and pasta shape/size (step 1: piece_size_class = NO_CUT_HISTORY, lot_acidity_band = LOT_PH_NOT_COMPUTED). Check how much vinegar went in and what shape you’re using — more vinegar or greater surface area (e.g., penne vs. spaghetti) means more residual acid.

Run 2 (2026-11-23): The pasta isn’t ruined — vinegar in the boil water mainly affects surface flavor and can slightly firm the texture, but 10 minutes at a simulated 100 °C (step 1: food_T_typical_C = 100 °C, hot_aqueous_minutes = 10) cooks it through.  

- Taste a piece now (step 1: acid_present = true, lot_members includes vinegar) — if the vinegar tang is mild, you can proceed.  
- If the flavor is too sharp, rinse briefly under hot running water (step 2: drained, acid_exposure_before = true) to wash off residual acid.  
- Pair with a sauce that welcomes acidity — tomato, lemon‑herb, or a vinaigrette — so any remaining tang becomes a feature (step 1: acid_exposure_before = false, but acid was present during cooking).  
- If the texture feels unusually firm, toss the pasta in the hot sauce for 1–2 minutes; the simulated thermal dose (10 min at 100 °C) already gelatinized the starch, so a quick finish will soften it.  
- Check whether salt was added (step 1: salt_present = NO_RECOGNIZED_MARKER) — if not, season the pasta or sauce generously now.

Run 3 (2026-11-23): Taste a piece first — the vinegar mostly drained away (step 1: acid_present = true, lot_members includes vinegar; step 2: lot_members now only pasta). If the tang is mild, proceed normally.

If the vinegar flavor is too sharp, give the drained pasta a quick 10-second rinse under hot tap water — this removes surface acid but also washes off starch that helps sauce cling (step 2: acid_exposure_before = true, contact_phase became UNKNOWN).

Choose a sauce that balances acidity — tomato, lemon-herb, or a creamy cheese sauce will complement the residual tang (step 1: acid_exposure_before changed false → true after boil).

Salt the pasta now in the sauce or finishing pan — no salt was detected in the cooking water (step 1: salt_present = NO_RECOGNIZED_MARKER, salt_exposure_before = false).

If the texture turned out softer than you like (simulated food_T_typical_C = 100°C for 10 min, thermal_state = SCENARIO_COMPUTED), use it in a baked pasta or casserole where a tender bite works well.

Unknown: actual vinegar concentration (step 1: lot_acidity_band = LOT_PH_NOT_COMPUTED) and pasta shape (piece_size_class = NO_CUT_HISTORY) — taste is your best guide.

**Plain model**, run 1.

The pasta is not ruined—the recipe explicitly calls for boiling it with vinegar. Just drain it as instructed and proceed with the rest of the dish.

Plain model, run 2.

No, the pasta isn't ruined—the recipe intentionally includes vinegar in the boiling water. Simply continue with the instructions and drain the pasta after the 10 minutes.

Plain model, run 3.

No, the pasta isn't ruined because the recipe intentionally includes vinegar in the cooking water. Simply drain the pasta as directed and continue with your recipe.

**Red chip on the page.** run 1: yes; run 2: no; run 3: no.

**State facts cited, run 1** (8/9 cited state facts match the engine's trace): step 1 acid_present = true (trace: true); step 1 salt_present = NO_RECOGNIZED_MARKER (trace: NO_RECOGNIZED_MARKER); step 1 thermal_state = SCENARIO_COMPUTED (trace: SCENARIO_COMPUTED); step 1 food_T_typical_C = 100.0 (trace: 100.0); step 1 hot_aqueous_minutes = 10.0 (trace: 10.0); step 2 acid_exposure_before = true (trace: true); step 2 lot_members = [pasta] (trace: pasta ✗); step 1 piece_size_class = NO_CUT_HISTORY (trace: NO_CUT_HISTORY); step 1 lot_acidity_band = LOT_PH_NOT_COMPUTED (trace: LOT_PH_NOT_COMPUTED)

**State facts cited, run 2** (6/6 cited state facts match the engine's trace): step 1 food_T_typical_C = 100 °C (trace: 100.0); step 1 hot_aqueous_minutes = 10 (trace: 10.0); step 1 acid_present = true (trace: true); step 2 acid_exposure_before = true (trace: true); step 1 acid_exposure_before = false (trace: false); step 1 salt_present = NO_RECOGNIZED_MARKER (trace: NO_RECOGNIZED_MARKER)

**State facts cited, run 3** (5/5 cited state facts match the engine's trace): step 1 acid_present = true (trace: true); step 2 acid_exposure_before = true (trace: true); step 1 salt_present = NO_RECOGNIZED_MARKER (trace: NO_RECOGNIZED_MARKER); step 1 salt_exposure_before = false (trace: false); step 1 lot_acidity_band = LOT_PH_NOT_COMPUTED (trace: LOT_PH_NOT_COMPUTED)

Run 1 (scratch launcher): 8/9, the one red chip is a checker artifact (the model wrote lot_members = [pasta]; the trace holds the list as pasta; the fact is right). Runs 2 and 3 (through tools/live_demo.sh and the /live page, run 2 inside the full 4-preset sequence): 6/6 and 5/5, no red chip.

**Verifier.** run 1: 8/9 cited state facts match the engine; run 2: 6/6 cited state facts match the engine; run 3: 5/5 cited state facts match the engine.

**Caveats and risks.** Food-science flags. (1) 'Acid can soften starch' (candidate run, not in the two UI runs) is doubtful: acid generally slows starch swelling, so the pasta is more likely to stay firm than go soft. Run 2 says vinegar 'can slightly firm the texture' (consistent with that) but also says a quick finish in hot sauce 'will soften it' because the simulated dose 'already gelatinized the starch' (doubtful). Run 3 says 'the vinegar mostly drained away', which the trace does not show (concentration unknown). (2) A hot-water rinse removing surface acid is fine but also removes starch; the answer says so. (3) The salt advice rests on 'no recognised salt marker', i.e. the recipe does not mention salt, not a measurement. (4) Advice wording varies per run and a red chip can appear on a correct fact (list formatting), as in run 1. Plain's advice is not better: it adds no fix.

**Why better.** The question says the vinegar was a mistake. Plain says 'No, the pasta isn't ruined because the recipe intentionally includes vinegar' and tells the cook to carry on: it dismisses the mistake and offers no fix. The system gives a taste check, a rinse, sauce choice and a salting step, ties them to the recorded state (acid in the pot, no salt marker, 10 min) and lists vinegar concentration and pasta shape as unknown. Evidence of cooking-advice quality beyond that: none; this is not a measured improvement.

**Why the pipeline matters here.** The engine records that vinegar is in the pot (acid_present = true), that the boil water carried no recognised salt marker (salt_present = NO_RECOGNIZED_MARKER, salt_exposure_before = false), the 10 hot-water minutes and a simulated 100 C food temperature (labelled simulated), and that vinegar concentration and pasta shape are unknown. The advice cites those facts and the engine checks each cited fact against its trace.

Sources: `reports/final/showcase/runs_v2/cand-t3f-pasta-vinegar.json` (2026-11-23), `reports/final/showcase/runs_v2/ui-pasta-vinegar-run1.json` (2026-11-23), `reports/final/showcase/runs_v2/ui-pasta-vinegar-run2.json` (2026-11-23).

## 4. Potatoes boiled 10 min, then fried at 180 C 8 min · TRUST_PRINCIPLED_UNKNOWN · PRINCIPLED_UNKNOWN

**Recipe.** Peel and dice the potatoes. Boil the potatoes in water for 10 minutes. Fry the potatoes in oil at 180 C for 8 minutes.

**Question.** How much vitamin C remains in the potatoes after this recipe?

**CulinaryState** (mode NUTRIENT, route UNKNOWN), run 1 (2026-11-23).

The amount of vitamin C remaining is not known from the available evidence because the measurement method/platform is unspecified. Near evidence IDs EVD-002349 and EVD-002453 exist but their numbers cannot be transferred to this context.

Run 2 (2026-11-23): For potato at step 4, vitc is not known from the evidence available for this context. Reasons: measurement method platform: MEAS_HAS_3_ROWS_PE_METHOD_NULL. A nearby row exists (EVD-002349, EVD-002453) but its number cannot be transferred to this context.

**Plain model**, run 1.

Boiling diced potatoes for 10 minutes typically leaches out 50–70% of their vitamin C into the water due to increased surface area and heat sensitivity. The subsequent deep-frying at 180 °C for 8 minutes degrades a further 20–40% of the remaining vitamin C, leaving only an estimated 15–30% of the original content.

Plain model, run 2.

After peeling, dicing, and boiling for 10 minutes, approximately 30–50% of the original vitamin C is lost due to leaching into the water and thermal degradation. The subsequent deep-frying at 180 °C for 8 minutes degrades roughly half of the remaining vitamin C, leaving only an estimated 15–25% of the initial content in the final dish.

**USDA R6 (nearest row only; a different process).** line 2245 POTATOES,BOILED,BROWNED = 60%.

**Plain implies retained.** run 1 [15, 30] (gap 30 points); run 2 [15, 25] (gap 35 points).

**Verifier.** run 1: claim verifier passed: LLM answer shown; run 2: claim verifier failed (REQUIRED_CAVEAT_MISSING): deterministic template shown.

**Stability.** route UNKNOWN, near evidence ids and no number identical; wording differs (run 2 used the template text).

**Caveats and risks.** Run 2 failed the claim verifier (REQUIRED_CAVEAT_MISSING), so the deterministic template was shown; the LLM wording can vary live. /live does not display PRIOR_PROCESS_CONTEXT; the answer text names the missing measurement method.

**Why better.** System says UNKNOWN and gives no number because a boil ran before the fry; plain states a confident 15-30% (15-25% in run 2) that nothing in the ledger supports. The nearest row (boiled and browned 60%) is a different process and is not transferred.

**Why the pipeline matters here.** State tracking decides applicability. By the fry step the trace shows two heat steps (10 hot-water minutes, then 8 hot-fat minutes). USDA R6 rows record one process, so the router lowers the answer to UNKNOWN with PRIOR_PROCESS_CONTEXT and names the nearby fry rows (EVD-002349, EVD-002453) without transferring their numbers. The same potatoes fried as a single step are DIRECT (saved run fry-potato-vitc, 80-85%). The plain model answers with a confident figure.

Sources: `reports/final/showcase/runs_v2/potato-boilfry-vitc.json` (2026-11-23), `reports/final/showcase/runs_v2/potato-boilfry-vitc-2.json` (2026-11-23).

## Run notes

- The 23 November candidate runs used a scratch launcher with the same handler and a 300 s model timeout and a 200/min rate limit. Final validation of the four presets is through `tools/live_demo.sh` and the /live page (see `reports/final/screens/runs/preflight_live_2026-11-23.txt`).
- Picks 1 and 4 are from `runs_v2/` runs of 23 November. Pick 2 is two runs on 23 November. Pick 3 (pasta) is one scratch-launcher run and two runs through the real /live UI via `tools/live_demo.sh` (`runs_v2/ui-pasta-vinegar-run1.json`, `run2.json`). Rice (`cand-t3e-rice-mushy*`) was the T3 pick until Kush chose pasta and is the documented runner-up.
- Nothing here is gold. Every run is `DIAGNOSTIC_ONLY` and `NO_GOLD`; AI review is not human verification.

Machine-readable contract: `reports/final/showcase/showcase_v2.json`. Progress log: `reports/final/showcase/PRESETS_PROGRESS.md`.
