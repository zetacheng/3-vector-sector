# Result Schema

## Immutability and provenance

Raw outputs are immutable and must not be edited manually. If a run is invalid, preserve it and record why. Processed results must identify the exact processing script and raw input used.

Every result directory must contain:

- `README.md` describing the gate, run, and artifact inventory;
- configuration, preferably `config.json`;
- raw output;
- a processed table;
- a verdict;
- the producing commit hash;
- the producing branch;
- the run date;
- environment information;
- regulator, cutoff, normalization, seeds, and operating point.

Recommended layout:

```text
results/<gate-id>/
  README.md
  config.json
  raw/
  processed/
  figures/
  verdict.md
  environment.txt
```

The result `README.md` must link to the implementing derivation note and scripts. Figures must be reproducible from the recorded raw and processed artifacts.
