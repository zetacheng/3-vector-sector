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
