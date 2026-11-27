# Vitamin C coverage extension · 25 November 2026

**AI review · 40 authored diagnostic recipes · local analysis only.** Branch `extend-vitc-coverage`.

| Configuration | Cited food-specific | Cited group reference | Rejected match | No row in returned packet |
|---|---:|---:|---:|---:|
| Original / coverage off | 9 | 0 | 2 | 29 |
| Last heat and aliases | 13 | 0 | 2 | 25 |
| Branch default | 13 | 17 | 2 | 8 |

The 40 inputs were recovered verbatim from the original local probe. The original 9/2/29 results were reproduced before editing the engine. Both rejected matches have identical responses in the default rerun, including their evidence and reasons. These are the salted tomatoes and the potatoes boiled before frying. Salt warning stays off by default.

## Every changed case

| Case | Authored recipe | Outcome | Cited reference |
|---|---|---|---|
| vitc-01 | Cut the broccoli into florets. Boil the broccoli in water for 5 minutes. | NO_ROW → DIRECT | Group · whole dish · EVD-016809=85.0% |
| vitc-02 | Cut the broccoli into florets. Steam the broccoli for 5 minutes. | NO_ROW → DIRECT | Group · whole dish · EVD-016811=85.0% |
| vitc-04 | Shred the cabbage. Boil the cabbage in water for 10 minutes. | NO_ROW → DIRECT | Group · whole dish · EVD-017046=55.0% |
| vitc-05 | Cut the cauliflower into florets. Boil the cauliflower in water for 8 minutes. | NO_ROW → DIRECT | Group · whole dish · EVD-016809=85.0% |
| vitc-06 | Boil the peas in water for 4 minutes. | NO_ROW → DIRECT | Group · whole dish · EVD-016809=85.0% |
| vitc-07 | Trim the green beans. Boil the green beans in water for 6 minutes. | NO_ROW → DIRECT | Group · whole dish · EVD-016809=85.0% |
| vitc-08 | Slice the carrots. Boil the carrots in water for 10 minutes. | NO_ROW → DIRECT | Group · whole dish · EVD-016433=85.0% |
| vitc-10 | Slice the peppers. Roast the peppers in the oven at 200 C for 25 minutes. | NO_ROW → DIRECT | Group · whole dish · EVD-016815=80.0% |
| vitc-11 | Slice the peppers. Fry the peppers in oil for 5 minutes. | NO_ROW → DIRECT | Group · edible part · EVD-016813=80.0% |
| vitc-15 | Bake the potatoes in their skins in the oven at 200 C for 60 minutes. | NO_ROW → DIRECT | Food-specific USDA · EVD-002141=80.0% |
| vitc-19 | Peel the sweet potatoes. Boil the sweet potatoes in water for 20 minutes. Drain the sweet potatoes. | NO_ROW → DIRECT | Food-specific USDA · EVD-002609=75.0% |
| vitc-25 | Halve the tomatoes. Grill the tomatoes for 8 minutes. | NO_ROW → DIRECT | Food-specific USDA · EVD-002791=95.0% |
| vitc-26 | Halve the tomatoes. Bake the tomatoes in the oven at 180 C for 30 minutes. | NO_ROW → DIRECT | Food-specific USDA · EVD-002765=95.0% |
| vitc-29 | Slice the onions. Fry the onions in oil for 10 minutes. | NO_ROW → DIRECT | Group · edible part · EVD-016437=85.0% |
| vitc-30 | Slice the zucchini. Fry the zucchini in oil for 5 minutes. | NO_ROW → DIRECT | Group · edible part · EVD-016813=80.0% |
| vitc-32 | Trim the asparagus. Boil the asparagus in water for 5 minutes. | NO_ROW → DIRECT | Group · whole dish · EVD-016809=85.0% |
| vitc-33 | Halve the brussels sprouts. Roast the brussels sprouts in the oven at 200 C for 25 minutes. | NO_ROW → DIRECT | Group · whole dish · EVD-016815=80.0% |
| vitc-34 | Boil the corn in water for 8 minutes. | NO_ROW → DIRECT | Group · whole dish · EVD-016809=85.0% |
| vitc-36 | Dice the turnips. Boil the turnips in water for 15 minutes. | NO_ROW → DIRECT | Group · whole dish · EVD-016433=85.0% |
| vitc-37 | Boil the beets in water for 40 minutes. | NO_ROW → DIRECT | Group · whole dish · EVD-016433=85.0% |
| vitc-38 | Slice the eggplant. Bake the eggplant in the oven at 200 C for 25 minutes. | NO_ROW → DIRECT | Group · whole dish · EVD-016815=80.0% |

## Causes and limits

- Trailing drainage selected a non-heating state with missing time, temperature and medium. The extension uses the boil step where the cited preparation row explicitly includes drainage.
- The parser emits a false peel event for the action token “skins.” For the specific “in their skins” phrase following baking, the extension selects the bake and the skin-on USDA row. The regression test covers a genuine subsequent peel separately.
- USDA tomato baking uses the BOILED/BAKED row. Grilling uses the BROILED arm of the FRIED/BROILED row. The answer names the grilling proxy. Lipid compatibility for that arm is checked on the broil context; the ledger evidence card retains the complete label.
- Bognár true retention is separately labelled from USDA TR/AR. The group chip and all answer paths state scope and portion. Whole-dish factors include cooking liquid and give no solid-food-only estimate. Drained recipes require the edible-part row. The frozen claim verifier budgets the value, and group wording is deterministic even if a hosted draft passes numeric checks.
- Eight no-row outputs remain. Kale, okra and mushrooms are outside the map. Tomatoes have no vetted simmer/stew rows. The preserved Bognár leafy rows lack spinach and cabbage pan-fry entries. Wash before boiling spinach is classified as a prior leach operation by the frozen gate. Its candidate row was withheld under PRIOR_PROCESS_CONTEXT. The unwashed test case has a valid labelled group reference.

## Regression evidence

- `CS_COVERAGE=off` reproduces all 40 saved JSON projections byte for byte. The underlying SHA256 covers all deterministic response fields, excluding top-level and per-stage timings.
- The four presentation presets produced identical local analysis responses with the original, off and default engines after the same timing exclusions. Their complete answer responses also matched when all runs used the same fixed local verbaliser and response timings were excluded.
- The full Python suite passed with **8,596 passed, 5 skipped and 44 deselected**. The Next.js production build and 28 credential-free preflight checks passed. Chrome rendered the amber GROUP VALUE chip and group evidence badge using actual loopback analysis.
- The snapshot verifier reported the original manifest hash `bf0f80611429552b1a8264bdedf56b03fef1323630e41b896b1e3cfd81a24025`. The content rebuild returned FRESH (18 files). The frozen source, registry, ledgers and snapshot assets match the freeze tag.

| Current presentation preset | Deterministic response SHA256 |
|---|---|
| preset-1 · tomato | `7f39483bd23d5ab5f42c151e401f0b9c2decce51132cfbf5b0aef36f5dd5281d` |
| preset-2 · tomato | `badd8abbd569dd3326a609f5619229ddd8290d97525224a6c7ce6be63a4ec231` |
| preset-3 · pasta | `8477c053674dea46d8eb472e67a14b1fdcb7ab1cf5d936cb8a097cd9102b0435` |
| preset-4 · potato | `bc1dddb38467b5555a0e0f63823af9b8df3a57e362aa8f82bc1c72da36c44dea` |

- Reproduce with `tools/coverage_probe.py --serve` and `tools/coverage_probe.py --out <path>`. Set `CS_COVERAGE=off`, `last_heat_step,alias`, or leave it unset before starting the service. The probe server exposes only local analysis.
- Hosted NVIDIA comparisons and publication of this branch await separate approval.
- The [basis and portion note](BOGNAR_BASIS_NOTE.md) and [crosswalk](bognar_group_map_v1.csv) are AI-reviewed and pending Parv’s scientific review.

## Draft update for Kush

The branch raises cited vitamin C coverage from 9 to 30 of the same 40 authored diagnostic recipes, with 13 food-specific rows and 17 explicitly labelled Bognár group references. Both original rejections still refuse. The four presentation presets produce identical local evidence and responses after timing fields are excluded. The signed snapshot and frozen benchmark artifacts are untouched. Salt warning remains off by default and the group crosswalk and basis are pending Parv’s review.
