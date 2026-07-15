# Results

Raw outputs are immutable and must never be edited manually. Processed results must record provenance, including the script and raw input used.

Every result directory must include a `README.md`, configuration, raw output, processed table, verdict, commit hash, branch, date, and environment information.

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

The top-level `raw/`, `processed/`, and `figures/` directories are staging areas only until gate-specific result records are imported or created.
