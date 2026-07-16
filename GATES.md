# Gate Registry

Allowed statuses: `PROPOSED`, `SPECIFIED`, `RUNNING`, `PASS`, `FAIL`, `INCONCLUSIVE`, `SUSPENDED`, `RETIRED`.

No completed gates were entered during infrastructure initialization.

## P3-FIERZ-01 — U(3) vector-singlet Fierz projection

Status: PASS

### Result

Historical migrated result: `G_omega=-G/N` under the imported convention.

### Independent reviewer verdict

PENDING

### PI acceptance

PENDING

### Claim-promotion status

Not eligible for VERIFIED until destination review and PI acceptance.

## P3-C6-01 — C6 and static sign bookkeeping

Status: FAIL

### Result

Historical positive-`G_V` stabilization route is attractive: `C6=-G_V/2` for `c_GW=1`.

### Independent reviewer verdict

PENDING

### PI acceptance

PENDING

### Claim-promotion status

Not eligible for VERIFIED until destination review and PI acceptance.

## P3-VEC-O1 — Isoscalar vector kinetic health

Status: PASS

### Scientific question

Is ordinary isoscalar vector-current polarization healthy?

### Scope

Ordinary O(q²) vector-current polarization, distinct from Paper 5 CP1/Berry O(k⁴).

### Locked assumptions

Imported vector-health conventions and regulator treatment.

### Inputs

`scripts/omega_gates.py`; `results/vector-health/raw/omega_O1_output.txt`.

### Analytic anchors

Ordinary transverse vector-current polarization.

### Regression anchors

`Z_V>0` at recorded cutoffs.

### Kill criterion

`Z_V<=0`.

### Required computations

O1 polarization evaluation.

### Required deliverables

Stored output and independent review.

### Result

`Z_V>0` in the migrated tested domain.

### Independent reviewer verdict

PENDING

### PI acceptance

PENDING

### Claim-promotion status

Not eligible for VERIFIED until destination review and PI acceptance.

## P3-VEC-O2 — Positive-GV four-fermion RPA route

Status: FAIL

### Scientific question

Does positive-GV subcritical RPA generate a repulsive static kernel?

### Scope

Original four-fermion RPA route.

### Locked assumptions

Imported static-energy and RPA denominator conventions.

### Inputs

`scripts/omega_gates.py`; `results/vector-health/raw/omega_O2_output.txt`.

### Analytic anchors

`V_eff=G_V/(1-G_V Pi_V)`.

### Regression anchors

Positive denominator and `V_eff>0` on recorded grid.

### Kill criterion

No repulsive kernel in tested domain.

### Required computations

O2 RPA scan.

### Required deliverables

Stored output and independent review.

### Result

Route remains attractive; resummation does not flip sign.

### Reviewer verdict

### Consequences

### Repository branch

### Relevant files

### Date opened

### Date closed

Historical FAIL; destination review pending.

## P3-VEC-O3 — Distinct hidden U(1)V omega route

Status: PASS

### Scientific question

Is the hidden U(1)V omega a distinct dynamical vector rather than failed O2 or the Paper 5 Berry connection?

### Scope

Omega existence, ordinary vector kinetic health, and nonzero baryon-current coupling.

### Locked assumptions

Imported U(3), ordinary-vector polarization, and Goldstone-Wilczek conventions.

### Inputs

`scripts/omega_gates.py`; `results/vector-health/raw/omega_O3_output.txt`; `results/vector-health/raw/omega_verdict.txt`.

### Analytic anchors

O(q²) ordinary vector polarization and Goldstone-Wilczek coupling.

### Regression anchors

`Z_w>0` and `g_omegaB!=0`.

### Kill criterion

Nonpositive kinetic coefficient or vanishing vector-current coupling.

### Required computations

O3 hidden-U(1)V evaluation.

### Required deliverables

Stored output, verdict, and independent review.

### Result

Migrated verdict: distinct in-framework omega exists; stabilization is viable only as a parametric route.

### Independent reviewer verdict

PENDING

### PI acceptance

PENDING

### Claim-promotion status

Not eligible for VERIFIED until destination review and PI acceptance.

### Consequences

Separates the viable omega route from failed O2 and Paper 5 Berry structure.

### Repository branch

`sync/legacy-vector-sector-migration`

### Relevant files

`derivations/vector-health/`, `scripts/omega_gates.py`, `results/vector-health/`.

### Date opened

Historical; imported 2026-07-15.

### Date closed

Historical PASS; destination review pending.

## P3-OMEGA-01 — Omega dynamization

Status: PASS

### Scientific question

Does the distinct omega have healthy induced dynamics and a repulsive static kernel?

### Scope

HS sign, Ward identity, kinetic term, mass, pole residue, baryon coupling, static kernel, and heavy-vector limit.

### Locked assumptions

Imported omega-dynamization conventions; `g0=20` is the recorded representative operating point.

### Inputs

`scripts/omega_dynamization.py`; `results/omega-dynamization/raw/omega_dyn_verdict.txt` and CSV artifacts.

### Analytic anchors

HS completion, Ward transversality, and Walecka static-energy regression.

### Regression anchors

`Z_omega>0`, `M_omega²>0`, positive residue, `g_omegaB!=0`, and positive D00 grid.

### Kill criterion

`Z_omega>0`, `M_omega²>0`, `g_omegaB!=0`, and `D_00(0,q)>0` hold for any `g0>0` and are coupling-independent health gates. The below-threshold narrow pole requires `g0>g0_thr=1/(4m² Z_omega)=10.58`; the recorded `g0=20` is representative, not derived from `G/N`.

### Required computations

Full omega dynamization chain.

### Required deliverables

Stored CSVs/output, verdict, and independent review.

### Result

Migrated verdict: health gates pass; representative `m_w²=0.17373<4m²=0.36` and positive residue.

### Independent reviewer verdict

PENDING

### PI acceptance

PENDING

### Claim-promotion status

Not eligible for VERIFIED until destination review and PI acceptance.

### Consequences

Supports a healthy repulsive omega kernel; continuum topological stabilization remains outside this gate.

### Repository branch

`sync/legacy-vector-sector-migration`

### Relevant files

`derivations/omega-dynamization/`, `scripts/omega_dynamization.py`, `results/omega-dynamization/`.

### Date opened

Historical; imported 2026-07-15.

### Date closed

Historical PASS; destination review pending.
