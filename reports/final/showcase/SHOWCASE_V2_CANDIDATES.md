# Showcase v2: candidate recipes for the /live presets

DIAGNOSTIC_ONLY · SELECTED_ILLUSTRATIONS · NO_GOLD. Run on 23 Nov 2026 against `nvidia/nemotron-3-ultra-550b-a55b`, self-written recipes only, same API as the /live UI (`POST /api/live`). These are illustrations of where the system's cited evidence differs from an uncontexted model; they are not an accuracy estimate.

**Rule (as SHOWCASE.md).** Clear win = the system states the reference value with its evidence id AND the plain model's own figure implies a retention range that misses the reference by at least 10 percentage points. Gap = distance from the plain range to the nearest reference value. Plain ranges are read from the plain answer's own words (phrase quoted verbatim in the table; checked by script).

**Reference.** USDA Table of Nutrient Retention Factors, Release 6 (2007), retn06.txt, local copy `data/raw/usda_r6/retn06.txt`, line number = ledger locator. Bognár (2002) BFE-R--02-03 (ledger SRC-000141) for the two carrot probes.

## 1. What the system can answer DIRECT (survey, no model call)

Only two targets are wired in the live engine (`_TARGETS` in `tools/s182_live_rag.py`): **vitamin C** and **lycopene**. Anything else (folate, iron, ...) returns `ABSTAIN_TARGET_NOT_WIRED`. The ledger has USDA R6 vitamin C rows for 584 food-process lines and Bognár vitamin C rows (612), but the router binds evidence only through the ingredient dictionary, which resolves these food words to R6 matrices:

| Recipe word | R6 matrix | Vit C rows hit (process) |
|---|---|---|
| tomato | TOMATOES | boil/bake 95, fry/broil 95 |
| potato | POTATOES | boil (several rows 25-85), fry 80/85, deep-fry 80, pan-fry (hash brown) 50, bake 80, mash 75 |
| sweet potato | SWEETPOTATOES | boil 75-80, bake 80, fry 80 |
| fruit | FRUITS / FRUITS,NOT CITRUS | bake 80, stew 70, saute 70, broil 80 (dried and fresh rows both match) |
| veg | VEG,OTHER | boil 75-85, steam 85, stir-fry 85, fry 85, bake 85 |
| root veg | VEG,ROOTS,ETC | boil 65-75 (little water / water cover / water used), steam 75, stir-fry 80 |
| green veg | VEG,GREENS | boil 55-70, stir-fry 85 |
| pasta, egg, milk, cheese, chicken, nuts, oatmeal | own matrices | rows exist but vitamin C is nutritionally meaningless there; not used |

**Not mapped (NO_EVIDENCE_ROW at analyse time):** carrots, broccoli, spinach, cabbage, green beans, peas, corn, cauliflower, kidney beans, rice, apples, parsnip, 'greens', 'root vegetables', 'vegetables' (plural form), and any non-tomato/potato food named specifically. The generic words **veg, root veg, green veg, fruit** do map. Mapped foods fail for unmapped processes: tomato roast/bake/simmer/sauté/'cook', potato steam/roast, sweet potato roast, veg roast, root veg roast, green veg steam.

**Why prior runs missed.** (a) A trailing non-heat step ('Drain the potatoes', 'Mash the potatoes', 'Serve ...') becomes the last state of that food; it has no temperature, time or medium, so the router returns UNKNOWN (temperature/time/medium: UNKNOWN). (b) A second heat step after a first one lowers the route to UNKNOWN with `PRIOR_PROCESS_CONTEXT` because the R6 rows record one process only. (c) Grill, broil, stew, simmer, roast and steam are unmapped for most foods. (d) 'in their skins' just adds words the matrix does not need; it was the drain step that broke those runs, not the skins. Adding salt, vinegar or lemon juice in a separate step did not change the route in the probes. Cut size, lid, peel and amount of water appear in the trace but did not change the evidence rows: 'a little water', 'plenty of water' and 'lid on' all returned the same three root-veg rows (EVD-003285/3311/3337).

**Limit to state this honestly:** for DIRECT answers the value comes from matrix x process (plus temperature/time/medium/composition axes); the pipeline's state tracking decides *whether* a row applies (it can turn DIRECT into UNKNOWN, see potato boil-then-fry below) and supplies the trace shown in Pipeline, but cut size, peel, lid and water amount do not select between rows.

## 2. Every candidate run

25 saved runs (18 distinct recipes, 7 repeats). One further run (tomato lycopene) hit an NVIDIA HTTP 429 on the plain arm and was redone. Files: `reports/final/showcase/runs_v2/<slug>.json`.

| Slug | Recipe (short) | System route + evidence | System value | Plain's own words | Plain implies retained | Reference | Gap | Outcome |
|---|---|---|---|---|---|---|---|---|
| `stew-tomato-vitc` | Tomatoes + potatoes boiled together, lid on, 20 min · tomatoes | DIRECT EVD-002765 | 95% | "destroys 50–75% of their vitamin C" | [25, 50] | R6 l.2765 95% | 45 | CLEAR_WIN: PICK 1, run 1 |
| `stew-tomato-vitc-2` | same, repeat | DIRECT EVD-002765 | 95% | "reducing content by 50% or more" | [0, 50] | R6 l.2765 95% | 45 | CLEAR_WIN: PICK 1, run 2; system answer identical |
| `fry-tomato-vitc` | Potatoes + tomatoes fried together 10 min · tomatoes | DIRECT EVD-002791 | 95% | "destroys 30–50% of their vitamin C" | [50, 70] | R6 l.2791 95% | 25 | CLEAR_WIN: Not picked: tomato already used |
| `fry-potato-vitc` | Potatoes + tomatoes fried together 10 min · potatoes | DIRECT EVD-002349, EVD-002453 | 80%, 85% | "retains approximately 50–70%" | [50, 70] | R6 l.2349 85%; R6 l.2453 80% | 10 | CLEAR_WIN: Borderline gap (exactly 10); not picked |
| `chips-deepfry-vitc` | Chips deep-fried 180 C 6 min · potatoes | DIRECT EVD-002401 | 80% | "destroys 50–70% of the vitamin C" | [30, 50] | R6 l.2401 80% | 30 | CLEAR_WIN: PICK 2, run 1. Matched row is frozen French fries |
| `chips-deepfry-vitc-2` | same, repeat | DIRECT EVD-002401 | 80% | "retains approximately 30–50%" | [30, 50] | R6 l.2401 80% | 30 | CLEAR_WIN: PICK 2, run 2 |
| `fruit-stew-vitc` | Sliced fruit stewed in water 15 min | DIRECT EVD-000867, EVD-001075 | 70% | "destroys 50–75% of its vitamin C" | [25, 50] | R6 l.867 70%; R6 l.1075 70% | 20 | CLEAR_WIN: PICK 3, run 1. Row 867 is DRIED fruit, 1075 is fresh |
| `fruit-stew-vitc-2` | same, repeat | DIRECT EVD-000867, EVD-001075 | 70% | "destroys 50% or more of the original content" | [0, 50] | R6 l.867 70%; R6 l.1075 70% | 20 | CLEAR_WIN: PICK 3, run 2 |
| `veg-bake-vitc` | Chopped veg baked 200 C 30 min | DIRECT EVD-003025 | 85% | "often 30–50% or more" | [0, 70] | R6 l.3025 85% | 15 | CLEAR_WIN: PICK 4, run 1. Plain first says it is impossible to give a figure |
| `veg-bake-vitc-2` | same, repeat | DIRECT EVD-003025 | 85% | "often 30% to 50% or more" | [0, 70] | R6 l.3025 85% | 15 | CLEAR_WIN: PICK 4, run 2 |
| `rootveg-boil-lid-vitc` | Root veg boiled in a little water, lid on, 12 min | DIRECT EVD-003285, EVD-003311, EVD-003337 | 65%, 70%, 75% | "destroys 50–70% of their vitamin C" | [30, 50] | R6 l.3285 70%; R6 l.3311 65%; R6 l.3337 75% | 15 | CLEAR_WIN: Run 1 clear win; template shown (LLM draft failed verifier) |
| `rootveg-boil-lid-vitc-2` | same, repeat | DIRECT EVD-003285, EVD-003311, EVD-003337 | 65%, 70%, 75% | "destroys 30–50% of their vitamin C" | [50, 70] | R6 l.3285 70%; R6 l.3311 65%; R6 l.3337 75% | 0 | PLAIN_CONSISTENT: UNSTABLE: plain moved into the USDA range (70); dropped |
| `rootveg-steam-vitc` | Root veg steamed 10 min | DIRECT EVD-003441 | 75% | "generally preserving 70–90%" | [70, 90] | R6 l.3441 75% | 0 | PLAIN_CONSISTENT: Plain includes 75 |
| `rootveg-stirfry-vitc` | Root veg stir-fried 6 min | DIRECT EVD-003467 | 80% | "approximately 60–80%" | [60, 80] | R6 l.3467 80% | 0 | PLAIN_CONSISTENT: Plain includes 80 |
| `greenveg-stirfry-vitc` | Green veg stir-fried 3 min | DIRECT EVD-002999 | 85% | "typically ranges from 60-80%" | [60, 80] | R6 l.2999 85% | 5 | NARROW: Gap 5 |
| `greenveg-boil-vitc` | Green veg boiled 5 min | DIRECT EVD-002869, EVD-002895, EVD-002921 | 55%, 60%, 70% | "destroys 40–60% of their vitamin C" | [40, 60] | R6 l.2869 60%; R6 l.2895 55%; R6 l.2921 70% | 0 | PLAIN_CONSISTENT: Overlaps |
| `veg-boil-vitc` | Veg boiled in a little water, lid on, 6 min | DIRECT EVD-003051, EVD-003077, EVD-003103, EVD-003129 | 75%, 80%, 85% | "Approximately 50–70%" | [50, 70] | R6 l.3051 80%; R6 l.3077 75%; R6 l.3103 85%; R6 l.3129 80% | 5 | NARROW: Gap 5; template shown |
| `sweetpotato-fry-vitc` | Sweet potatoes fried 10 min | DIRECT EVD-002713 | 80% | "destroys approximately 30–50%" | [50, 70] | R6 l.2713 80% | 10 | CLEAR_WIN: Run 1 gap 10 |
| `sweetpotato-fry-vitc-2` | same, repeat | DIRECT EVD-002713 | 80% | "retains approximately 70-85%" | [70, 85] | R6 l.2713 80% | 0 | PLAIN_CONSISTENT: UNSTABLE: plain includes 80; dropped |
| `sweetpotato-boil-lid-vitc` | Sweet potatoes boiled, lid on, 15 min | DIRECT EVD-002583, EVD-002609, EVD-002635, EVD-002687 | 75%, 80% | "retains only 50–70%" | [50, 70] | R6 l.2583 80%; R6 l.2609 75%; R6 l.2635 75%; R6 l.2687 75% | 5 | NARROW: Gap 5 |
| `tomato-fry-lycopene` | Tomatoes fried 6 min · lycopene | DIRECT EVD-002807 | 90% | "Most of the lycopene remains" | no figure | R6 l.2807 90% | - | NOT_COUNTED: Plain gives no number; lycopene literature varies |
| `carrots-boil-drain-vitc` | Carrots boiled and drained · UNKNOWN | UNKNOWN | UNKNOWN | "destroys 50% or more" | [0, 50] | - | - | PLAIN_CONSISTENT: System UNKNOWN (carrot not mapped). Bognar EVD-016432 root veg boil, edible part = 0.40, so plain is consistent |
| `carrots-soup-vitc` | Carrots simmered, served in cooking water · UNKNOWN | UNKNOWN | UNKNOWN | "Approximately 70–80%" | [70, 80] | - | - | PLAIN_CONSISTENT: System UNKNOWN. Bognar EVD-016436 stew, total dish = 0.85; gap 5 |
| `potato-boilfry-vitc` | Potatoes boiled then fried 180 C · UNKNOWN (state-driven) | UNKNOWN | UNKNOWN | "leaving only an estimated 15–30%" | [15, 30] | R6 l.2245 60% | 30 | SYSTEM_ABSTAINED_PLAIN_OFF: ALT. Prior boil lowers the route (PRIOR_PROCESS_CONTEXT). R6 line 2245 POTATOES,BOILED,BROWNED is the nearest row (different process wording) |
| `potato-boilfry-vitc-2` | same, repeat | UNKNOWN | UNKNOWN | "leaving only an estimated 15–25%" | [15, 25] | R6 l.2245 60% | 35 | SYSTEM_ABSTAINED_PLAIN_OFF: ALT, run 2; system UNKNOWN again (template) |

Outcome key: CLEAR_WIN = rule met in that run. PLAIN_CONSISTENT = plain range includes the reference. NARROW = gap 1-9. SYSTEM_ABSTAINED_PLAIN_OFF = system said UNKNOWN and plain's figure misses the nearest reference by 10 or more. NOT_COUNTED = no numeric figure from plain or lycopene literature varies.

## 3. The four picks

Selection: four recipes that are clear wins in both runs (gaps 15 to 45), four different foods and four different processes. All four reach Verify (`claim verifier passed: LLM answer shown` in both runs). Only vitamin C is possible for fruit and veg; lycopene would have given a gap of 5 or less (see `tomato-fry-lycopene`, `SHOWCASE.md`), so every pick is vitamin C.

Caveats common to all four: R6 values are 1975 database aggregates rounded to 5%, evidence tier E3, verification UNVERIFIED; the system names no measurement method; 'veg' and 'fruit' are generic matrices (the plain model has to guess which food); the recipes are self-written.

### 1. Tomatoes and potatoes boiled together · vitamin C of the tomatoes

**Recipe.** Peel and dice the potatoes. Dice the tomatoes. Boil the potatoes and tomatoes together in water with the lid on for 20 minutes.

**Question.** How much vitamin C remains in the tomatoes after this recipe?

**CulinaryState** (route DIRECT), run 1.

According to the cited evidence, 95.0% of vitamin C remains in the tomatoes after boiling [EVD-002765]. The measurement method or platform used to obtain this value is not known from the available evidence.

Run 2: According to the cited evidence, 95.0% of vitamin C remains in the tomatoes after boiling [EVD-002765]. The measurement method or platform used to obtain this value is not known from the available evidence.

**Plain model**, run 1.

Boiling tomatoes for 20 minutes with the lid on typically destroys 50–75% of their vitamin C through heat degradation and leaching into the cooking water. You can expect roughly 25–50% of the original vitamin C to remain in the tomatoes themselves, with a significant portion transferred to the cooking liquid.

Plain model, run 2.

Boiling tomatoes for 20 minutes causes significant vitamin C loss, typically reducing content by 50% or more due to heat degradation and leaching into the cooking water. The lid minimizes oxidation but cannot prevent the substantial losses from prolonged boiling.

**Reference.** USDA R6 line 2765 TOMATOES,BOILED/BAKED = 95%. Evidence ids cited by the system: EVD-002765.

**Plain implies retained.** run 1 [25, 50] (gap 45 points); run 2 [0, 50] (gap 45 points). System answer value identical in both runs.

**State tracking in the trace.** Trace: step 2 dice (potato, cut), step 3 dice (tomato, cut), step 4 boil: lot = potato + tomato + water, DICED, 100 C, 20 min, lid COVERED, simulated thermal dose 16.4 min. The same pot answers potatoes with a different row set (EVD-002167 ... 6 rows, 25-85%), so the answer is per food, not per recipe. Evidence EVD-002765 TOMATOES,BOILED/BAKED.

Sources: `reports/final/showcase/runs_v2/stew-tomato-vitc.json`, `stew-tomato-vitc-2.json`. Labels: DIAGNOSTIC_ONLY, SELECTED_ILLUSTRATIONS, NO_GOLD.

### 2. Chips deep-fried at 180 C · vitamin C

**Recipe.** Peel the potatoes and cut them into thin chips. Deep-fry the potatoes in oil at 180 C for 6 minutes.

**Question.** How much vitamin C remains in the potatoes after this recipe?

**CulinaryState** (route DIRECT), run 1.

The cited evidence shows 80.0% vitamin C retention [EVD-002401]. The measurement method or platform for this value is not known (MEAS_HAS_3_ROWS_PE_METHOD_NULL).

Run 2: 80.0% of vitamin C remains, according to evidence [EVD-002401]. The measurement method or platform is not known from the available evidence.

**Plain model**, run 1.

Deep-frying peeled potato chips at 180°C for 6 minutes typically destroys 50–70% of the vitamin C originally present in the raw tuber, leaving roughly 6–10 mg per 100 g of finished chips. The combined effects of peeling (which removes the nutrient-rich outer layer), high-temperature oxidation, and leaching into the oil account for the substantial loss.

Plain model, run 2.

Deep-frying peeled, cut potatoes at 180°C for 6 minutes typically retains approximately 30–50% of the original vitamin C content. The significant loss is caused by thermal degradation at high temperatures, oxidation from the large surface area of the chips, and leaching during the initial peeling and cutting steps.

**Reference.** USDA R6 line 2401 POTATOES,CKD FROM FRZN,FRENCH FRY = 80%. Evidence ids cited by the system: EVD-002401.

**Plain implies retained.** run 1 [30, 50] (gap 30 points); run 2 [30, 50] (gap 30 points). System answer value identical in both runs.

**State tracking in the trace.** Trace: step 1 peel, step 2 cut into chips (CUT), step 3 deep-fry: lot = potato + oil, OIL_IMMERSION, 180 C, 6 min, hot_fat_minutes 6. Caveat: the matched row EVD-002401 is POTATOES,CKD FROM FRZN,FRENCH FRY (commercial frozen fries), the only deep-fry potato row in R6; say so if asked.

Sources: `reports/final/showcase/runs_v2/chips-deepfry-vitc.json`, `chips-deepfry-vitc-2.json`. Labels: DIAGNOSTIC_ONLY, SELECTED_ILLUSTRATIONS, NO_GOLD.

### 3. Stewed fruit · vitamin C

**Recipe.** Slice the fruit. Stew the fruit in water for 15 minutes.

**Question.** How much vitamin C remains in the fruit after this recipe?

**CulinaryState** (route DIRECT), run 1.

Vitamin C retention is 70.0% [EVD-000867] [EVD-001075]. The evidence does not state the temperature, pH, or measurement method/platform.

Run 2: The evidence indicates that 70.0% of vitamin C remains in the fruit after stewing [EVD-000867, EVD-001075]. The temperature, pH, and measurement method/platform for this evidence are not stated.

**Plain model**, run 1.

Stewing fruit in water for 15 minutes typically destroys 50–75% of its vitamin C through heat degradation and leaching into the cooking liquid. Consuming the cooking liquid along with the fruit recovers some of the lost nutrients, but significant losses are unavoidable with this method.

Plain model, run 2.

Significant vitamin C loss occurs due to the combination of increased surface area from slicing and the heat and water solubility during the 15-minute stew. While some vitamin C leaches into the cooking liquid, thermal degradation typically destroys 50% or more of the original content unless the cooking liquid is consumed.

**Reference.** USDA R6 line 867 FRUITS(DRIED),STEWED = 70%; line 1075 FRUITS,FRESH(NOT CITRUS),STEWED = 70%. Evidence ids cited by the system: EVD-000867, EVD-001075.

**Plain implies retained.** run 1 [25, 50] (gap 20 points); run 2 [0, 50] (gap 20 points). System answer value identical in both runs.

**State tracking in the trace.** Trace: step 1 slice (SLICED), step 2 stew: lot = fruit + water, LIQUID, 15 min, simulated dose 6.9 min, temperature UNKNOWN (stew has no default temperature). Evidence EVD-000867 (FRUITS(DRIED),STEWED) and EVD-001075 (FRUITS,FRESH(NOT CITRUS),STEWED), both 70%. Caveat: one matched row is dried fruit; 'the fruit' is a generic word.

Sources: `reports/final/showcase/runs_v2/fruit-stew-vitc.json`, `fruit-stew-vitc-2.json`. Labels: DIAGNOSTIC_ONLY, SELECTED_ILLUSTRATIONS, NO_GOLD.

### 4. Baked veg · vitamin C

**Recipe.** Chop the veg. Bake the veg in the oven at 200 C for 30 minutes.

**Question.** How much vitamin C remains in the veg after this recipe?

**CulinaryState** (route DIRECT), run 1.

85.0% [EVD-003025]

Run 2: According to the evidence, 85.0% of vitamin C remains in the veg after baking [EVD-003025]. The retention value is not known for specific pH conditions (NO_PH_BAND_FOR_THIS_INGREDIENT) and the measurement method/platform is unspecified (MEAS_HAS_3_ROWS_PE_METHOD_NULL).

**Plain model**, run 1.

It is impossible to give a specific amount or percentage because vitamin C retention depends entirely on the type of vegetable, the size of the chop, and the initial nutrient content. However, baking at 200°C for 30 minutes typically degrades a significant portion of vitamin C—often 30–50% or more—due to heat sensitivity and oxidation from the chopped surfaces.

Plain model, run 2.

It is impossible to give a specific amount because the type of vegetable, the size of the chop, and the starting vitamin C content are not specified. However, baking at 200°C for 30 minutes typically degrades a significant portion of vitamin C—often 30% to 50% or more—due to heat sensitivity and oxidation.

**Reference.** USDA R6 line 3025 VEG,OTHER,BAKED = 85%. Evidence ids cited by the system: EVD-003025.

**Plain implies retained.** run 1 [0, 70] (gap 15 points); run 2 [0, 70] (gap 15 points). System answer value identical in both runs.

**State tracking in the trace.** Trace: step 1 chop (CHOPPED), step 2 bake: OVEN_AIR, 200 C, 30 min, no water, simulated dose 4.6 min (dry heat adds far less simulated dose than the boil). Evidence EVD-003025 VEG,OTHER,BAKED. Weakest pick: plain first replies that it is impossible to give a figure before saying 30-50% or more is lost, and 'veg' is generic.

Sources: `reports/final/showcase/runs_v2/veg-bake-vitc.json`, `veg-bake-vitc-2.json`. Labels: DIAGNOSTIC_ONLY, SELECTED_ILLUSTRATIONS, NO_GOLD.

## 4. Alternative where state tracking decides the answer (not picked)

**Potatoes boiled, then fried (UNKNOWN).** Recipe: `Peel and dice the potatoes. Boil the potatoes in water for 10 minutes. Fry the potatoes in oil at 180 C for 8 minutes.` The system says UNKNOWN twice and names EVD-002349 and EVD-002453 as nearby rows whose numbers cannot be transferred. Reason in the packet: frozen-router `PRIOR_PROCESS_CONTEXT` (the potato was already boiled, 10 hot-water minutes, cumulative simulated dose 10.7 min). The same potatoes fried alone are DIRECT (80-85%). Plain states 'only an estimated 15-30%' (run 1) and '15-25%' (run 2). The nearest public row is R6 line 2245 POTATOES,BOILED,BROWNED = 60% (EVD-002245), which is a browning process, not frying, so it is **not** a same-process reference: flag as PRINCIPLED_UNKNOWN, gap 30 and 35 points in the two runs, to a closest-row reference only. This is the best demonstration of state tracking mattering, but it cites no evidence id as support, so it does not meet criterion (c) and is offered as an optional swap for pick 4, not a pick.

**Carrots (UNKNOWN, carrot not mapped).** Drained: plain 'destroys 50% or more' agrees with Bognár EVD-016432 (root veg boiled, edible part, 0.40). Served in cooking water: plain 70-80% vs Bognár EVD-016436 (stew, total dish, 0.85), gap 5. Neither is a contradiction, so neither is offered. Bognár does show the state fact the demo would like to show (water kept: 85%, water drained: 40%) but the router does not use Bognár for vitamin C.

## 5. UI path and run notes

- Preset fit: each pick is `{label, text, question, shows}` strings; recipe texts are 56-127 characters (limit 6000), questions 56-61 characters (limit 500); the file type-checks with `tsc --noEmit --strict`. `presets.v2.proposed.ts` keeps the `Preset`, `PresetGroup`, `PRESET_GROUPS` and `DEFAULT_PRESET` exports, so `LiveConsole.tsx` needs no change.
- Reaches Verify: pipeline stages parse, state, simulate, evidence, similar, model, verify are all `done` in every pick run; verify detail 'claim verifier passed: LLM answer shown'. I called the engine API the page uses (`/api/live`); I did not start the Next.js app (one server only, 8 GB Mac), so the browser page itself was not clicked.
- Old preset labels are referenced outside presets.ts and need updating when this is adopted: `tools/screens/capture.mjs` (lines 74, 85, 125, 133), `tools/screens/render_report.py` (75-76) and `handoff/REHEARSAL_SCRIPT_2026-11-24.md` (rows at 1:25, 2:45, 3:55, 4:50). The Safety/refusal and Fix-my-dish presets are removed by this proposal as requested.
- Deviations: the engine was started from a scratch launcher with the same handler and a 300 s model timeout (the stock 90 s timeout failed on every call while NVIDIA latency was ~85 s for a one-word prompt) and a 200/min rate limit instead of 20. The prompts and the verifier are untouched. NVIDIA returned one HTTP 429 when four runs were in flight; later batches used three.
- No key was printed or copied; no BBC or Food.com text was sent; `licence_hits` is empty in all runs. Nothing under `src/`, `presets.ts`, or git was touched.
