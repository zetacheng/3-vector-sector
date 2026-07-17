# Independent review verdict — Paper 3 vector sector

## Reviewer

Claude (independent destination reviewer).

## Date

2026-07-16.

## Branch and base

Branch `fix/audit-p3-2026-07-16` (HEAD `1e48432`); archive base `c41d7f1`.

## Environment

Clean Linux environment, Python 3.12.3, numpy 2.4.4. All checks were run
independently, not read from the implementer's report.

## Verdict

ACCEPTED. The vector-sector gates are closed and the accepted claims are
eligible for promotion to `VERIFIED`.

## Independent checks performed

- **Dangling-gate guard is live.** Inserting a bogus ID (`P3-CLAUDE-BOGUS`)
  into `CLAIMS.md` makes `test_claimed_gates_are_registered` FAIL. The guard
  enforces that every gate cited in the claim ledger is registered.
- **Anchors are live.** Mutating the production polarization (`PiT_single`
  x 1.01) makes three tests FAIL, including
  `test_omega_regeneration_matches_archive_with_portable_tolerances`. The
  regression anchors are not vacuous.
- **Imports.** All seven intra-package imports are explicit relative
  (`from .module import ...`); no flat or package-absolute imports remain.
- **Bare invocation.** All six scripts run with no `PYTHONPATH` set.
- **Reproduction.** `Z_omega = +0.26245`, `M_omega^2 = +0.19051`,
  `g_omegaB = +1.94964`, `Z_pole = +3.10859`.
- **Archive immutability.** `git diff c41d7f1..HEAD` touches no
  `results/*/raw/` file; after a re-run `git status --porcelain` is empty and
  `regen/` is correctly ignored.
- **Suite.** 12 passed (up from 5 at migration).
- **Documentation.** `environment.txt` records both environments and states
  that byte identity is environment-scoped while the tolerance test is the
  portable criterion. `P3-OMEGA-01`'s kill criterion correctly separates the
  coupling-independent health gates (`Z_omega>0`, `M_omega^2>0`,
  `g_omegaB!=0`, `D_00(0,q)>0` for any `g0>0`) from the `g0 > g0_thr = 10.58`
  pole condition, and marks `g0 = 20` representative, not derived.

## Accepted deviation

The `PYTHONUTF8=1` deviation reported by the implementer is accepted: it is
benign, disclosed, and it affected neither `PYTHONPATH` nor any number.

## Rows promoted to `VERIFIED`

- `P3-C-001` — Pure U(3) vector-singlet Fierz projection gives
  `G_omega = -G/N` (gate `P3-FIERZ-01`).
- `P3-C-002` — Ordinary isoscalar vector polarization is healthy
  (gate `P3-VEC-O1`).
- `P3-C-004` — `C6 = -G_V/2` when `c_GW = 1` (gate `P3-C6-01`).
- `P3-C-005` — A distinct dynamical omega exists and its static interaction
  is repulsive (gates `P3-VEC-O3`, `P3-OMEGA-01`).

Each satisfies the `VERIFIED` bar: a closed gate, reproducible artifacts, and
reviewer acceptance.

## Rows deliberately not promoted

- `P3-C-003` — stays `FAILED`. The four-fermion positive-`G_V` route does not
  supply a repulsive static kernel: subcritical RPA gives `V_eff(q) > 0` for
  all tested q and resummation enhances attraction rather than flipping it.
  A failed claim is a verified *result*, not a verified *claim*; its status is
  unchanged and only its re-verification is recorded.
- `P3-C-006` — stays `SUPPORTED`. It is an *input* claim: a healthy repulsive
  dynamical omega channel exists and is available as an input to a separate
  topological-stability gate. It may be cited only as an input claim, never as
  establishing stabilization.
- `P3-C-007` — stays `PROPOSED`. It is a proposal that the omega sector may
  contribute to the induced gravitational coupling; the induced-gravity budget
  is checked in the companion emergent-gravity paper. It may be cited only as
  a proposal, never as establishing the Newton constant.

## Related gates

`P3-FIERZ-01`, `P3-C6-01`, `P3-VEC-O1/O2/O3`, `P3-OMEGA-01`.
