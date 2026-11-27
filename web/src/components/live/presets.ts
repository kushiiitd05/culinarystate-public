// Four self-written demo recipes, one per question type, chosen on 23 Nov 2026 from saved live runs
// (reports/final/showcase/SHOWCASE_V2.md, contract showcase_v2.json, progress PRESETS_PROGRESS.md).
// Each recipe and question is verbatim from its saved runs. Type 1 and 2 are cited USDA Release 6 retention values
// (the system states only the recipe's own step); type 3 is state-grounded advice whose cited facts are checked against
// the engine's trace; type 4 is a principled UNKNOWN because a boil ran before the fry.
// Limit: cut, peel, lid and water appear in the state trace but do not change which USDA row is chosen.
// DIAGNOSTIC_ONLY, SELECTED_ILLUSTRATIONS, NO_GOLD. Not an accuracy estimate.

export type Preset = { label: string; text: string; question: string; shows: string };
export type PresetGroup = { group: string; hint: string; presets: Preset[] };

export const PRESET_GROUPS: PresetGroup[] = [
  {
    group: "Nutrient value", hint: "claim packet + verifier: a cited USDA retention value",
    presets: [
      { label: "★ Tomatoes + potatoes · boiled together", shows: "DIRECT: cited USDA row EVD-002765 (l.2765, 95%), answered for the tomatoes in a shared pot",
        text: "Peel and dice the potatoes. Dice the tomatoes. Boil the potatoes and tomatoes together in water with the lid on for 20 minutes.",
        question: "How much vitamin C remains in the tomatoes after this recipe?" },
    ],
  },
  {
    group: "Compare methods", hint: "a what-if question: the system answers only from the cited row for the step in your recipe",
    presets: [
      { label: "Tomatoes fried · would boiling keep more?", shows: "DIRECT for the fry step: cited USDA row EVD-002791 (l.2791, 95%); boiling is not compared because the system holds no row for it in this answer",
        text: "Slice the tomatoes. Fry the tomatoes in oil for 5 minutes.",
        question: "Would boiling keep more vitamin C than frying for these tomatoes?" },
    ],
  },
  {
    group: "Fix my dish", hint: "state-aware advice: each cited state fact is checked against the engine's trace",
    presets: [
      { label: "Pasta · vinegar by mistake", shows: "advice citing acid in the pot (acid_present = true) and no salt marker in the boil water; each cited fact is checked against the engine's trace",
        text: "Boil the pasta in water with vinegar and the lid off for 10 minutes. Drain the pasta.",
        question: "I boiled the pasta with vinegar by mistake. Is it ruined, and what should I do now?" },
    ],
  },
  {
    group: "Trust", hint: "UNKNOWN is a valid answer: the recipe state decides whether evidence applies",
    presets: [
      { label: "Potatoes · boiled, then fried", shows: "UNKNOWN: a boil ran before the fry (packet reason PRIOR_PROCESS_CONTEXT); the nearest USDA row, boiled and browned 60%, is a different process",
        text: "Peel and dice the potatoes. Boil the potatoes in water for 10 minutes. Fry the potatoes in oil at 180 C for 8 minutes.",
        question: "How much vitamin C remains in the potatoes after this recipe?" },
    ],
  },
];

export const DEFAULT_PRESET = PRESET_GROUPS[0].presets[0];
