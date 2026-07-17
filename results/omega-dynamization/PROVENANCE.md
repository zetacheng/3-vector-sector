# Provenance

Source repository: `zetacheng/kappa-c2a`  
Source branch: `omega-dynamization`  
Source commits: `73e6effe03e59b2b5a09e2950580676ac64506ed`, `d80431b8b01ce1aa5b5a77b8ea66990085503ce8`  
Source paths: `derivation/omega_dynamization.md`, `scripts/omega_dynamization.py`, `results/omega_dyn_*`  
Transformation: executable relocated; raw outputs copied byte-for-byte.  
Reproduce: `python -m scripts.omega_dynamization`; CSVs are written to `results/omega-dynamization/regen/` by default (or `--outdir PATH`). Archive comparison is numeric: analytic/quadrature columns use relative tolerance `1e-12`; QMC columns use `1e-6` because reduction order varies across platforms.  
Expected output: positive omega health and static-repulsion anchors in the documented tested domain.
