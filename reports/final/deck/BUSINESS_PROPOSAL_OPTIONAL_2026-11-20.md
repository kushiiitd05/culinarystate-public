# A cooking-state API for recipe platforms

Recipe platforms, smart-appliance makers, meal-kit providers and nutrition apps could use an API that explains which evidence applies to a cooking step. The service would accept a recipe and a question and return a structured state trace, the evidence basis, a response and a reason when the evidence runs out.

A pilot would integrate the API into a recipe platform's recipe editor. An editor could inspect ingredient and process changes, compare the conditions against the source, and see what the claim packet permits. The platform could choose the language model while keeping the same deterministic state and evidence rules.

The signed Explorer and local console demonstrate the proposed interaction. The USDA-checked examples show the cited value where the plain model estimates, and the boil-then-fry example shows the state turning an answer into UNKNOWN. This is a proposal only: buyer interviews have not been done, and no market figures are claimed. The next steps are buyer interviews and a pilot with a recipe partner that holds the rights to its recipes.

The first pilot would define a human-verified reference set, collect cook feedback on abstention and advice, and agree on data rights with the recipe partner. Ingredient coverage, evidence gaps and unknown mixture properties determine where the pilot can offer useful answers.
