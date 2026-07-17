# Claim Ledger

Allowed statuses: `PROPOSED`, `SUPPORTED`, `VERIFIED`, `FAILED`, `RETIRED`, `CONDITIONAL`, `INCONCLUSIVE`.

`VERIFIED` requires a closed gate, reproducible artifacts, and reviewer acceptance. `SUPPORTED` is weaker than `VERIFIED`. Failed and retired claims must remain recorded so that the scientific history is auditable.

| Claim ID | Claim | Status | Evidence | Gate | Paper section | Last reviewed |
|---|---|---|---|---|---|---|
| P3-C-001 | Pure U(3) vector-singlet Fierz projection gives `G_omega=-G/N`. | VERIFIED | Migrated gate artifacts. Independently reproduced and accepted 2026-07-16 (clean-environment reproduction; mutation-tested anchors; archive verified within portable tolerances; 12/12 tests). See `reviews/claude/2026-07-16-vector-sector.md`. | P3-FIERZ-01 | §The model's own vector content: Fierz projection | 2026-07-16 |
| P3-C-002 | Ordinary isoscalar vector polarization is healthy. | VERIFIED | Migrated O1 artifacts. Independently reproduced and accepted 2026-07-16 (clean-environment reproduction; mutation-tested anchors; archive verified within portable tolerances; 12/12 tests). See `reviews/claude/2026-07-16-vector-sector.md`. | P3-VEC-O1 | §The model's own vector content: attractive route | 2026-07-16 |
| P3-C-003 | The four-fermion positive-`G_V` vector route supplies a repulsive static kernel. | FAILED | O2: subcritical RPA gives `V_eff(q) > 0` for all tested q; resummation enhances attraction and never flips it. Independently re-verified 2026-07-16. | P3-VEC-O2 | §The model's own vector content: attractive route | 2026-07-16 |
| P3-C-004 | `C6=-G_V/2` when `c_GW=1`. | VERIFIED | Migrated C6 artifacts. Independently reproduced and accepted 2026-07-16 (clean-environment reproduction; mutation-tested anchors; archive verified within portable tolerances; 12/12 tests). See `reviews/claude/2026-07-16-vector-sector.md`. | P3-C6-01 | §The universal coefficient of a Proca field | 2026-07-16 |
| P3-C-005 | A distinct dynamical omega exists and its static interaction is repulsive. | VERIFIED | Migrated O3/omega artifacts. Independently reproduced and accepted 2026-07-16 (clean-environment reproduction; mutation-tested anchors; archive verified within portable tolerances; 12/12 tests). See `reviews/claude/2026-07-16-vector-sector.md`. | P3-VEC-O3, P3-OMEGA-01 | §The model's own vector content: Dynamization | 2026-07-16 |
| P3-C-006 | A healthy repulsive dynamical omega channel exists and is available as an input to a separate topological-stability gate. | SUPPORTED | O3 + omega dynamization artifacts | P3-OMEGA-01 | §The model's own vector content: What this does and does not establish | 2026-07-16 |
| P3-C-007 | The omega sector may contribute to the induced gravitational coupling. | PROPOSED | Paper 3 supplies pole, mass, residue and coupling; Paper 2 checks the induced-gravity budget. | None | §Status of the dark-energy interpretation | 2026-07-16 |
