# A4 Brief → Pattern → SVG Experiment

Purpose: verify the first end-to-end generation flow from a structured Creative Brief through Design Knowledge retrieval and Composition Strategy projection to visible SVG candidates.

Flow:

```text
Brief
→ retrieve Design Knowledge Patterns
→ rank by contextual fit
→ project top patterns to current DAM fixture
→ render SVG candidates
→ compare
```

Two briefs are included:

- `visual-first`: strong primary visual, poster-like, bold/immersive
- `information-first`: higher information density, calm/editorial/readable

Expected retrieval order from the preceding experiment:

- visual-first: Poster Overlay → Hero Dominant → Editorial
- information-first: Editorial → Hero Dominant → Poster Overlay

This experiment tests pipeline connectivity, not final design quality. Pattern retrieval score remains distinct from rendered design quality evaluation.
