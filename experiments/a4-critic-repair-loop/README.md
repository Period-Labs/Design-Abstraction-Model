# A4 Critic → Repair → Re-critique Loop

Purpose: verify that Critic findings can drive explicit DAM repairs without regenerating the whole design.

Cases:

- **Editorial**: event date wraps to two lines. The repair policy first widens the date region into available space before the hero region; if needed it reduces font size within a floor. Content is preserved.
- **Poster Overlay**: overlay legibility is unknown because the current experiment has no real image pixels/color analysis. The system must leave this unresolved rather than inventing a repair.

Flow:

```text
Projected DAM
→ Pattern Critic
→ observed / unknown risks
→ explainable repair operations only
→ DAM revision
→ Re-critique
```

This experiment distinguishes a repairable observed failure from an evidence gap.
