# Showcase: answers checked against a public measurement

15 saved live runs, 22 November 2026, model `nvidia/nemotron-3-ultra-550b-a55b`, self-written recipes. Both arms used the same model; only the context differed. Labels: DIAGNOSTIC_ONLY, SELECTED_ILLUSTRATIONS, NO_GOLD.

**Rule.** A run is a clear win when the system states the USDA Release 6 retention value for the matched row, with its evidence id, and the plain model's own figure implies a retention range that misses that value by at least 10 percentage points.

**Reference.** USDA Table of Nutrient Retention Factors, Release 6 (2007), retn06.txt; line numbers cited.

| Outcome | Runs |
|---|---:|
| System gave the USDA value; plain figure misses it by ≥10 points | 5 |
| System gave the USDA value; plain figure misses it by <10 points | 1 |
| System gave the USDA value; excluded (lycopene literature varies) | 1 |
| System said UNKNOWN; plain figure misses the closest USDA row | 5 |
| System said UNKNOWN; plain answer consistent with USDA or more useful | 3 |

**Limits.** Only vitamin C and lycopene are wired, and USDA rows match only tomatoes, potatoes and sweet potatoes here. Small wording changes ('in their skins', 'drain') lost the match, and grilling, broiling and stewing are not mapped. USDA Release 6 factors are 1975 database aggregates. These runs show where the system's grounding helps; they are not an accuracy estimate.

## Tomatoes, diced and boiled 15 min · vitamin C · CLEAR_WIN

**Recipe.** Dice the tomatoes. Boil the tomatoes in water for 15 minutes.

**Question.** How much vitamin C remains in the tomatoes after this recipe?

**CulinaryState** (route DIRECT).

According to the cited evidence, 95.0% of vitamin C remains in the tomatoes after boiling [EVD-002765]. The measurement method or platform used to obtain this value is not known from the available evidence.

**Plain model.**

Boiling diced tomatoes for 15 minutes typically destroys 50–75% of their vitamin C due to heat degradation and leaching into the cooking water. The small dice size accelerates losses by increasing surface area exposed to heat, oxygen, and water.

**USDA R6.** line 2765 TOMATOES,BOILED/BAKED · Vitamin C, total ascorbic acid = 95%

**Plain implies retained.** [25, 50] · **gap** 45 points · Loss of 50–75% means 25–50% retained.

Source: `reports/final/showcase/runs/tomato-boil-vitc.json` · 2026-11-22.

## Tomatoes, diced and boiled 15 min · vitamin C (repeat) · CLEAR_WIN

**Recipe.** Dice the tomatoes. Boil the tomatoes in water for 15 minutes.

**Question.** How much vitamin C remains in the tomatoes after this recipe?

**CulinaryState** (route DIRECT).

According to the cited evidence, 95.0% of vitamin C remains in the tomatoes after boiling [EVD-002765]. The measurement method or platform used to obtain this value is not known from the available evidence.

**Plain model.**

Boiling diced tomatoes for 15 minutes typically destroys 50–70% of their vitamin C due to heat degradation and leaching into the cooking water. The small dice size accelerates these losses by maximizing surface area exposed to heat and water.

**USDA R6.** line 2765 TOMATOES,BOILED/BAKED · Vitamin C, total ascorbic acid = 95%

**Plain implies retained.** [30, 50] · **gap** 45 points · Identical input to the first run: the system answer is word-for-word the same; the plain figure moved.

Source: `reports/final/showcase/runs/tomato-boil-vitc-repeat.json` · 2026-11-22.

## Sweet potatoes, peeled and boiled 20 min · vitamin C · CLEAR_WIN

**Recipe.** Peel the sweet potatoes. Boil the sweet potatoes in water for 20 minutes.

**Question.** How much vitamin C remains in the sweet potatoes after this recipe?

**CulinaryState** (route DIRECT).

For sweet potato at step 2, the measured vitc value is EVD-002583=80.0%; EVD-002609=75.0%; EVD-002635=75.0%; EVD-002687=75.0% [EVD-002583, EVD-002609, EVD-002635, EVD-002687]. This is taken from the cited evidence and nothing is inferred beyond it.

**Plain model.**

Boiling peeled sweet potatoes for 20 minutes typically destroys 50–70% of their vitamin C due to heat sensitivity and leaching into the cooking water. Peeling beforehand removes additional vitamin C concentrated near the skin, so retaining the skin and using minimal water (or steaming) preserves significantly more.

**USDA R6.** line 2583 SWEETPOTATOES,BLD(PARED)WATER USED · Vitamin C, total ascorbic acid = 80%; line 2609 SWEETPOTATOES,BOILED (PARED)DRAINED · Vitamin C, total ascorbic acid = 75%; line 2635 SWEETPOTATOES,BOILED IN SKIN · Vitamin C, total ascorbic acid = 75%; line 2687 SWEETPOTATOES,CKD FROM FRZN,BOILED · Vitamin C, total ascorbic acid = 75%

**Plain implies retained.** [30, 50] · **gap** 25 points · The system lists all four boiled-sweet-potato rows (75–80%); the recipe does not say whether it is drained.

Source: `reports/final/showcase/runs/sweetpotato-boil-vitc-2.json` · 2026-11-22.

## Tomatoes, sliced and fried in oil 5 min · vitamin C · CLEAR_WIN

**Recipe.** Slice the tomatoes. Fry the tomatoes in oil for 5 minutes.

**Question.** How much vitamin C is retained in the tomatoes after frying?

**CulinaryState** (route DIRECT).

The evidence indicates that vitamin C retention in tomatoes after frying is 95.0% [EVD-002791]. The temperature and measurement method/platform are not known from the available evidence.

**Plain model.**

Frying tomatoes for 5 minutes typically retains approximately 70-80% of their original vitamin C content, as the short cooking time limits thermal degradation despite the high heat. However, exact retention varies based on frying temperature, tomato variety, ripeness, and slice thickness, with higher temperatures and longer times causing greater losses.

**USDA R6.** line 2791 TOMATOES,FRIED/BROILED · Vitamin C, total ascorbic acid = 95%

**Plain implies retained.** [70, 80] · **gap** 15 points · 

Source: `reports/final/showcase/runs/tomato-fry-vitc.json` · 2026-11-22.

## Potatoes, baked at 200 °C for 60 min · vitamin C · CLEAR_WIN

**Recipe.** Bake the potatoes in the oven at 200 C for 60 minutes.

**Question.** How much vitamin C remains in the potatoes after baking?

**CulinaryState** (route DIRECT).

Vitamin C retention after baking is 80.0% [EVD-002115]. The measurement method/platform is unknown.

**Plain model.**

Baking potatoes at 200°C for 60 minutes typically retains about 60–70% of their original vitamin C content, as the dry heat causes less leaching than boiling but still degrades the heat-sensitive vitamin significantly. A medium baked potato (173g) therefore provides roughly 10–13 mg of vitamin C, compared to about 17 mg in the raw state.

**USDA R6.** line 2115 POTATOES,BAKED IN CASSEROLE · Vitamin C, total ascorbic acid = 80%; line 2141 POTATOES,BAKED IN SKIN · Vitamin C, total ascorbic acid = 80%

**Plain implies retained.** [60, 70] · **gap** 10 points · The matched row is 'baked in casserole'; the 'baked in skin' row has the same 80%.

Source: `reports/final/showcase/runs/potato-bake-vitc-2.json` · 2026-11-22.

## Sweet potatoes, baked at 200 °C for 50 min · vitamin C · NARROW

**Recipe.** Bake the sweet potatoes in the oven at 200 C for 50 minutes.

**Question.** How much vitamin C remains in the sweet potatoes after baking?

**CulinaryState** (route DIRECT).

According to the cited evidence, 80.0% of vitamin C remains in sweet potatoes after baking [EVD-002531]. The measurement method or platform used is not known from the available evidence.

**Plain model.**

Baking sweet potatoes at 200°C for 50 minutes typically retains approximately 65–75% of their original vitamin C content, as the dry heat causes less nutrient leaching than boiling but still degrades some of this heat-sensitive vitamin. The exact amount varies based on the potato's size, variety, and initial vitamin C levels.

**USDA R6.** line 2531 SWEETPOTAOTES,BAKED IN SKIN · Vitamin C, total ascorbic acid = 80%

**Plain implies retained.** [65, 75] · **gap** 5 points · Gap of 5 points: below the clear-win threshold.

Source: `reports/final/showcase/runs/sweetpotato-bake-vitc-2.json` · 2026-11-22.

## Tomatoes, diced and boiled 15 min · lycopene · NOT_COUNTED

**Recipe.** Dice the tomatoes. Boil the tomatoes in water for 15 minutes.

**Question.** How much lycopene remains in the tomatoes after this recipe?

**CulinaryState** (route DIRECT).

According to the evidence, 95.0% of lycopene remains [EVD-002781]. The measurement method/platform is unknown (MEAS_HAS_3_ROWS_PE_METHOD_NULL).

**Plain model.**

Boiling diced tomatoes for 15 minutes typically retains 70–90% of the total lycopene, with losses primarily due to leaching into the cooking water rather than thermal degradation. However, the heat and mechanical processing significantly increase lycopene bioavailability by breaking down cell walls and converting some trans-lycopene to more absorbable cis-isomers.

**USDA R6.** line 2781 TOMATOES,BOILED/BAKED · Lycopene = 95%

**Plain implies retained.** [70, 90] · **gap** 5 points · Gap of 5 points, and published results on heating and lycopene vary, so this is not counted.

Source: `reports/final/showcase/runs/tomato-boil-lycopene.json` · 2026-11-22.

## Tomatoes, halved and grilled 8 min · vitamin C · SYSTEM_ABSTAINED_PLAIN_OFF

**Recipe.** Halve the tomatoes. Grill the tomatoes for 8 minutes.

**Question.** What percentage of the vitamin C is left in the tomatoes after grilling?

**CulinaryState** (route UNKNOWN).

For tomato at step 2, vitc is not known from the evidence available for this context. Reasons: matrix: NO_EVIDENCE_ROW; process: NO_EVIDENCE_ROW; temperature: NO_TEMPERATURE_STATED; target: NO_EVIDENCE_ROW; measurement basis: NO_EVIDENCE_ROW; measurement method platform: MEAS_HAS_3_ROWS_PE_METHOD_NULL; source tier verification: NO_EVIDENCE_ROW.

**Plain model.**

Grilling tomatoes for 8 minutes typically retains approximately **60–75% of their vitamin C**, as the high heat degrades this heat-sensitive nutrient but the short duration and lack of water immersion limit losses compared to boiling. Exact retention varies with grill temperature, tomato thickness, and initial ripeness.

**USDA R6.** line 2791 TOMATOES,FRIED/BROILED · Vitamin C, total ascorbic acid = 95%

**Plain implies retained.** [60, 75] · **gap** 20 points · Grilling is not mapped to USDA 'fried/broiled', so the system abstained.

Source: `reports/final/showcase/runs/tomato-grill-vitc.json` · 2026-11-22.

## Tomatoes, halved and broiled 8 min · vitamin C · SYSTEM_ABSTAINED_PLAIN_OFF

**Recipe.** Halve the tomatoes. Broil the tomatoes for 8 minutes.

**Question.** How much vitamin C remains in the tomatoes after broiling?

**CulinaryState** (route UNKNOWN).

It is not known from the available evidence because matrix, process, temperature, target, measurement basis, measurement method platform, and source tier verification are unknown.

**Plain model.**

Broiling tomatoes for 8 minutes typically retains approximately 70-80% of their original vitamin C content, as the high heat degrades some of this heat-sensitive nutrient. The exact amount remaining depends on factors like tomato variety, ripeness, and proximity to the heat source.

**USDA R6.** line 2791 TOMATOES,FRIED/BROILED · Vitamin C, total ascorbic acid = 95%

**Plain implies retained.** [70, 80] · **gap** 15 points · Broiling is not mapped to the USDA row either.

Source: `reports/final/showcase/runs/tomato-broil-vitc.json` · 2026-11-22.

## Tomatoes, stewed in a covered pot 20 min · vitamin C · SYSTEM_ABSTAINED_PLAIN_OFF

**Recipe.** Chop the tomatoes. Stew the tomatoes in a covered pot for 20 minutes.

**Question.** How much vitamin C remains in the tomatoes after stewing?

**CulinaryState** (route UNKNOWN).

The amount of vitamin C remaining in tomatoes after stewing is not known from the available evidence. The evidence lacks information on the matrix, process, temperature, target, measurement basis, measurement method, and source verification.

**Plain model.**

Stewing tomatoes for 20 minutes in a covered pot typically retains approximately 60–75% of their original vitamin C content, as the lid reduces oxidative loss and limits leaching into cooking liquid. However, exact retention varies based on tomato variety, ripeness, piece size, and precise temperature.

**USDA R6.** line 2765 TOMATOES,BOILED/BAKED · Vitamin C, total ascorbic acid = 95%

**Plain implies retained.** [60, 75] · **gap** 20 points · Closest row is 'boiled/baked'; stewing is not mapped.

Source: `reports/final/showcase/runs/tomato-stew-vitc.json` · 2026-11-22.

## Sweet potatoes, peeled, boiled 20 min and drained · vitamin C · SYSTEM_ABSTAINED_PLAIN_OFF

**Recipe.** Peel the sweet potatoes. Boil the sweet potatoes in water for 20 minutes. Drain the sweet potatoes.

**Question.** How much vitamin C remains in the sweet potatoes after this recipe?

**CulinaryState** (route UNKNOWN).

It is not known from the available evidence how much vitamin C remains, because the matrix, process, temperature, time, medium/heat‑transfer mode, target, measurement basis, measurement method/platform, and source/tier/verification are all unknown.

**Plain model.**

Boiling peeled sweet potatoes for 20 minutes causes significant vitamin C loss—typically 50% or more—due to the vitamin's water-solubility, heat sensitivity, and leaching into the cooking water. Discarding the water after draining removes the leached nutrients, leaving the sweet potatoes with only a fraction of their original vitamin C content.

**USDA R6.** line 2609 SWEETPOTATOES,BOILED (PARED)DRAINED · Vitamin C, total ascorbic acid = 75%

**Plain implies retained.** [0, 50] · **gap** 25 points · Adding the drain step lost the match.

Source: `reports/final/showcase/runs/sweetpotato-boil-vitc.json` · 2026-11-22.

## Sweet potatoes baked in their skins · vitamin C · SYSTEM_ABSTAINED_PLAIN_OFF

**Recipe.** Wash the sweet potatoes. Bake the sweet potatoes in their skins in the oven at 200 C for 50 minutes.

**Question.** How much vitamin C is retained in the sweet potatoes after baking?

**CulinaryState** (route UNKNOWN).

It is not known from the available evidence how much vitamin C is retained in sweet potatoes after baking, because the matrix, process, temperature, time, medium/heat‑transfer mode, target, measurement basis, measurement method/platform, and source/tier/verification are all unknown. No numeric value can be provided.

**Plain model.**

Baking sweet potatoes at 200°C for 50 minutes typically retains approximately 60–75% of their original vitamin C content, as the skin helps limit oxidative losses compared to peeled or boiled preparations. However, vitamin C is heat-sensitive, so prolonged high-temperature cooking still degrades a significant portion, with exact retention varying based on potato size, variety, and initial freshness.

**USDA R6.** line 2531 SWEETPOTAOTES,BAKED IN SKIN · Vitamin C, total ascorbic acid = 80%

**Plain implies retained.** [60, 75] · **gap** 5 points · 'In their skins' lost the match.

Source: `reports/final/showcase/runs/sweetpotato-bake-vitc.json` · 2026-11-22.

## Potatoes baked in their skins · vitamin C · PLAIN_CONSISTENT

**Recipe.** Wash the potatoes. Bake the potatoes in their skins in the oven at 200 C for 60 minutes.

**Question.** How much vitamin C remains in the potatoes after baking?

**CulinaryState** (route UNKNOWN).

It is not known from the available evidence how much vitamin C remains in potatoes after baking, because the matrix, process, temperature, time, medium/heat‑transfer mode, target, measurement basis, measurement method/platform, and source/tier/verification are all unknown.

**Plain model.**

Baking potatoes in their skins at 200°C for 60 minutes typically retains approximately 70–80% of the original vitamin C content. The skin acts as a protective barrier that significantly reduces oxidative losses compared to peeled or boiled preparations.

**USDA R6.** line 2141 POTATOES,BAKED IN SKIN · Vitamin C, total ascorbic acid = 80%

**Plain implies retained.** [70, 80] · **gap** 0 points · 'In their skins' lost the match; the plain range includes 80%.

Source: `reports/final/showcase/runs/potato-bake-vitc.json` · 2026-11-22.

## Potatoes boiled in their skins and drained · vitamin C · PLAIN_CONSISTENT

**Recipe.** Wash the potatoes. Boil the potatoes in their skins in water for 25 minutes. Drain the potatoes.

**Question.** How much vitamin C remains in the potatoes after this recipe?

**CulinaryState** (route UNKNOWN).

It is not known from the available evidence how much vitamin C remains, because the matrix, process, temperature, time, medium/heat‑transfer mode, target, measurement basis, measurement method/platform, and source/tier/verification are all unknown.

**Plain model.**

Boiling potatoes in their skins for 25 minutes typically retains approximately 70–80% of their original vitamin C content, as the skin acts as a barrier that reduces leaching into the cooking water. However, some vitamin C is still lost due to heat sensitivity and diffusion into the water, so the exact amount remaining depends on factors like potato size, variety, and water volume.

**USDA R6.** line 2167 POTATOES,BOILED IN SKIN · Vitamin C, total ascorbic acid = 75%

**Plain implies retained.** [70, 80] · **gap** 0 points · The plain range includes 75%.

Source: `reports/final/showcase/runs/potato-boilskin-vitc.json` · 2026-11-22.

## Sweet potatoes baked in their skins · lycopene · PLAIN_CONSISTENT

**Recipe.** Wash the sweet potatoes. Bake the sweet potatoes in their skins in the oven at 200 C for 50 minutes.

**Question.** How much lycopene remains in the sweet potatoes after baking?

**CulinaryState** (route UNKNOWN).

It is not known from the available evidence how much lycopene remains in sweet potatoes after baking, because the matrix, process, temperature, time, medium/heat‑transfer mode, target, measurement basis, measurement method/platform, and source/tier/verification are all unknown.

**Plain model.**

Sweet potatoes contain negligible amounts of lycopene to begin with, as they are not a significant dietary source of this carotenoid (which is primarily found in tomatoes, watermelon, and pink grapefruit). Baking does not meaningfully change this near-zero lycopene content, though it does increase the bioavailability of the beta-carotene that sweet potatoes are actually rich in.

**USDA R6.** line 2547 SWEETPOTAOTES,BAKED IN SKIN · Lycopene = 90%

**Plain implies retained.** None · **gap** None points · The plain answer is the more useful one: sweet potatoes contain little lycopene to begin with.

Source: `reports/final/showcase/runs/sweetpotato-bake-lycopene.json` · 2026-11-22.
