# Paper 3 Legacy Ownership Inventory

Date audited: 2026-07-15  
Destination: `zetacheng/3-vector-sector`  
Audit branch: `sync/legacy-vector-sector-migration`

## Sources and refs inspected

| Source repository | Refs inspected | Audit result |
|---|---|---|
| `zetacheng/kappa-c2a` | `main`, `u3-fierz-gate`, `c6-gate`, `omega-gate`, `omega-dynamization`, `c2a`, `claude/c2a-kappa-u-skyrme-35v1ap`, `topo-mass-radius`, all interface/wrinkle refs | Mixed historical repository. Exact vector-sector artifacts are identified below; other material remains with its owning paper. |
| `zetacheng/yukawa-sparc-fits` | `main`, `gates-g1-g2`, `rc-floor`, `claude/intrinsic-scatter-comparison`, `claude/repo-setup-rerun-q0wws6`, and all reachable history | No Paper 3 authority found. See the explicit audit record in `archive/LEGACY_YUKAWA_SPARC_FITS_AUDIT.md`. |

Classification values: `PAPER3_AUTHORITATIVE`, `PAPER3_SUPPORTING`, `PAPER1_OWNED`, `PAPER2_OWNED`, `PAPER4_OWNED`, `PAPER5_OWNED`, `CROSS_PAPER_REFERENCE_ONLY`, `AMBIGUOUS_REQUIRES_REVIEW`, `OBSOLETE_OR_SUPERSEDED`.

## Paper 3 vector-sector candidates from kappa-c2a

| Source branch/ref | Source commit | Original path(s) | Subject | Ownership | Destination if imported | Inclusion or exclusion reason |
|---|---|---|---|---|---|---|
| `u3-fierz-gate` | `c02d1ff0cbb0a8d721e62da95865307153a31643` | `derivation/u3_fierz.md` | U(3) Fierz conventions, Dirac trace formula, flavor projection, and anchor resolution | PAPER3_AUTHORITATIVE | `derivations/u3-fierz/u3_fierz.md` | Load-bearing Paper 3 vector-singlet projection. |
| `u3-fierz-gate` | `08d8504949c28825c551f7c201f4f4e50636fcac` | `scripts/u3_fierz_gate.py`, `results/u3_fierz_output.txt`, `results/u3_fierz_verdict.txt` | Executable U(3) Fierz gate and accepted historical verdict | PAPER3_AUTHORITATIVE | `scripts/u3-fierz/`, `results/u3-fierz/` | Reproduces the historical result \(G_\omega=-G/N\) with audit anchors. |
| `c6-gate` | `0ba85e578d438f4f9abcb2a10c501e74acc0b190` | `derivation/c6_matching.md`, `scripts/c6_gate.py`, `scripts/c_gw_loop.py`, `results/c6_bookkeeping_output.txt`, `results/c_gw_output.txt` | Goldstone-Wilczek matching and C6/static-sign bookkeeping | PAPER3_AUTHORITATIVE | `derivations/c6/`, `scripts/c6/`, `results/c6/` | Vector-sector use of the matching; topological normalization is only a cross-paper dependency. |
| `c6-gate` | `9515bd6d9d9d4a1a2a66290b97c8ec0ebcf2b71b` | `results/c6_verdict.txt` | C6 verdict: positive historical \(G_V\) route is attractive and does not stabilize | PAPER3_AUTHORITATIVE | `results/c6/` | Preserves the failed/retired Paper 3 stabilization route. |
| `omega-gate` | `c81ebccab734f5ddbe35d3548639977beeb67dd5` | `derivation/omega_gates.md`, `scripts/omega_gates.py`, `results/omega_O1_output.txt` | O1 ordinary isoscalar vector-current polarization | PAPER3_AUTHORITATIVE | `derivations/vector-health/`, `scripts/vector-health/`, `results/vector-health/` | Establishes ordinary vector-current health, distinct from the Paper 5 Berry structure. |
| `omega-gate` | `0d57a16cbcb3a4c6738f479e44c021bbf0686220` | `derivation/omega_gates.md`, `scripts/omega_gates.py`, `results/omega_O2_output.txt` | O2 positive-\(G_V\) four-fermion RPA route | PAPER3_AUTHORITATIVE | `derivations/vector-health/`, `scripts/vector-health/`, `results/vector-health/` | Historical route is failed/retired; it remains recorded rather than removed. |
| `omega-gate` | `0a58e2c96387b9b0f9c253f6c20ec2833de222ff` | `derivation/omega_gates.md`, `scripts/omega_gates.py`, `results/omega_O3_output.txt`, `results/omega_verdict.txt` | O3 distinct hidden \(U(1)_V\)/omega existence route | PAPER3_AUTHORITATIVE | `derivations/vector-health/`, `scripts/vector-health/`, `results/vector-health/` | Exact O3 commit verified from Git history; the shorthand SHA in the migration request was not used. |
| `omega-dynamization` | `73e6effe03e59b2b5a09e2950580676ac64506ed` | `derivation/omega_dynamization.md` | HS, polarization, Ward, pole, static-kernel, static-energy derivation | PAPER3_AUTHORITATIVE | `derivations/omega-dynamization/omega_dynamization.md` | Authoritative Paper 3 dynamical omega derivation. |
| `omega-dynamization` | `d80431b8b01ce1aa5b5a77b8ea66990085503ce8` | `scripts/omega_dynamization.py`, `results/omega_dyn_D00.csv`, `results/omega_dyn_Zomega.csv`, `results/omega_dyn_energy.csv`, `results/omega_dyn_output.txt`, `results/omega_dyn_verdict.txt` | Omega dynamization executable, immutable outputs, and verdict | PAPER3_AUTHORITATIVE | `scripts/omega-dynamization/`, `results/omega-dynamization/` | Covers \(Z_\omega>0\), \(M_\omega^2>0\), residue, coupling, static kernel, energy, and caveats. |
| `main` | `0f153e84574781230ca9a42aa9993bf7092f9262` | Mixed aggregate tree | Merge point containing both vector and topological material | OBSOLETE_OR_SUPERSEDED | None | Use exact gate commits above, not the mixed aggregate tree, for provenance. |
| `c2a` | `82b272940976166b547d4a7b6899c895d610e814` | `derivation/diagram_classes.md`, `docs/C2a_spec.md`, `derive_classes.py`, `derive_kappa_closed.py`, `pv_check.py`, `results/RESULTS_C2a.md`, `results/TaskA_closed_form.md`, `results/TaskB_PV_signcheck.md`, and C2a outputs | C2a five-class derivative expansion and related topological coefficient work | PAPER5_OWNED | None | Authoritative ownership has moved to `zetacheng/5-topological-sector`; do not duplicate. |
| `claude/c2a-kappa-u-skyrme-35v1ap` | `cba89de41183d08c587af5187edfbc8de659df9f` | `results/TaskB_PV_signcheck.md`, `results/pv_signcheck_output.txt` | PV regulator sign check | PAPER5_OWNED | None | Paper 5 regulator proof; excluded. |
| `topo-mass-radius` | `6a20b05e0899a878fde214c44cf77a8610d7516f` | Whole branch, including topological-mass-radius solver, outputs, and verdict | Mixed topology/omega/dark-matter framing route | AMBIGUOUS_REQUIRES_REVIEW | None | Requires a later scope split; neither imported nor assigned to Paper 3 wholesale. |
| `de-interface-wrinkle`, `driven-interface-wrinkle`, `sea-interface-phase-conversion`, `wrinkle-bound-excitation` | `5ee543c9c7c37082c1053f438aa10a4a65ee7234`, `2a80c9db07654c51978891f6bac4a9518ea8a6dd`, `1cd94b5dde72745006b3fec67b40b227fd8eaacb`, `17c187df09966e2a89bb73489d5cdd121ade3f21` | Whole branches | Sea-interface, cosmological, and wrinkle routes | PAPER4_OWNED | None | Paper 4 subject matter; excluded from Paper 3. |
| `main` and historical root | `e4f6578`, `cc7384c` | `fierz_verify.py`, aggregate and legacy helper files | Early mixed lineage helpers | OBSOLETE_OR_SUPERSEDED | None | Exact gate scripts supersede these ambiguous lineage helpers. |

## yukawa-sparc-fits audit candidates

| Source branch/ref | Source commit | Original path(s) | Subject | Ownership | Destination if imported | Inclusion or exclusion reason |
|---|---|---|---|---|---|---|
| `main` | `a0e60186790a895ff6c753c9672b1d78f03afb41` | `data/`, `figures/`, `results/`, `scripts/` | SPARC/RAR fitting and galaxy-population analysis | PAPER1_OWNED | None | Primary tree is Paper 1 scope. |
| `gates-g1-g2` | `10619550e9a29fb6cafeaf3e5ff884d000ac8b45` | `GATES.md`, fitting scripts/results | RAR statistical gates | PAPER1_OWNED | None | No upstream Paper 3 derivation is present. |
| `rc-floor` | `db02d3e132633910c752cdeb6aafe1b1f8280de5` | fitting scripts/results | Halo/core-radius censoring | PAPER1_OWNED | None | Galaxy phenomenology. |
| `claude/intrinsic-scatter-comparison` | `f09ce0e1f4a975c45a7c9bb7f42cb4f4b56c69e4` | fitting scripts/results | Intrinsic-scatter likelihood comparison | PAPER1_OWNED | None | Galaxy phenomenology. |
| `claude/repo-setup-rerun-q0wws6` | `fd3b2b615194ed076df3d45cbe97fd0f2e4f2452` | `data/SPARC_Lelli2016c.mrt`, fitting scripts/results | RAR refit and SPARC source import | PAPER1_OWNED | None | SPARC data and fits must not be copied. |

**NO AUTHORITATIVE PAPER 3 ARTIFACTS FOUND IN `yukawa-sparc-fits`.** A downstream phenomenological use of a parameter would not transfer ownership of its upstream derivation; no such derivation was found in the inspected tree or reachable history.
