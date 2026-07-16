# Provenance

Source repository: `zetacheng/kappa-c2a`  
Source branch: `c6-gate`  
Source commits: `0ba85e578d438f4f9abcb2a10c501e74acc0b190`, `9515bd6d9d9d4a1a2a66290b97c8ec0ebcf2b71b`  
Source paths: `derivation/c6_matching.md`, `scripts/c6_gate.py`, `scripts/c_gw_loop.py`, `results/c6_*`, `results/c_gw_output.txt`  
Transformation: executable relocated; raw outputs copied byte-for-byte.  
Reproduce: `python -m scripts.c6_gate` and `python -m scripts.c_gw_loop`  
Expected output: `C6=-G_V*c_GW^2/2`, hence `-G_V/2` for `c_GW=1`.
