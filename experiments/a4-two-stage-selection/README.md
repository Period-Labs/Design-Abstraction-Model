# A4 Two-stage Pattern Selection

This experiment separates two decisions:

1. **Knowledge retrieval** — which Design Knowledge Pattern fits the Brief/context?
2. **Projected result evaluation** — after applying the Pattern to the current DAM state, does the derived visual state support the intent while satisfying hard constraints?

The experiment uses the same visual-first and information-first briefs as `a4-pattern-retrieval`.

Expected result with the current experimental evaluator:

- visual-first → `poster-visual-overlay`
- information-first → `editorial`

The result is not ground truth. It demonstrates that a Pattern can rank highly at retrieval time but still needs post-projection validation and critique.
