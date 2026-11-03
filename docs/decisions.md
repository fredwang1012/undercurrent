# Decisions

Dated entries, oldest first: date, decision, reason.

- **2026-11-03. Shortlist rule** for the driver study:
  - 4–8 drivers, one per family (energy, oilseed/crush, grains, producer FX, buyer FX, dollar, weather).
  - Within a family, keep the member with, in this order:
    1. a free daily or weekly source covering 2008–2026 with real-time dates;
    2. the clearest economic story for the target set;
    3. the strongest selection-window evidence.
  - Drop monthly series.
  - Drop near-duplicates (|corr| ≥ 0.7 with a kept driver).
  - The statistics are reported, not used as a gate (rule 8).
