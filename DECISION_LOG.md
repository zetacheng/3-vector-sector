# Decision Log

This log is append-only. Corrections and reversals must be recorded as new entries that reference the decision they supersede.

## 2026-07-15 — Separate the five papers into five repositories

### Decision

Maintain each paper in a separate repository, with this repository dedicated only to Paper 3.

### Reason

Separate repositories enforce scientific scope, provenance, gate ownership, review history, and reproducibility boundaries for each paper.

### Evidence

The Principal Investigator supplied the five-repository mapping during infrastructure initialization.

### Consequences

Do not import, merge, or develop material assigned to another paper repository here. Cross-paper dependencies must be referenced explicitly rather than copied silently.

### Supersedes

None.

### Related gate

None; administrative infrastructure decision.

### Related branch and files

`main`; repository governance files.

## 2026-07-15 — Migrate Paper 3 vector authority from kappa-c2a

### Decision

Migrate scoped Fierz, C6, vector-health, and omega records to Paper 3; keep the mixed legacy repository archive-only.

### Reason

The ownership inventory identifies exact Paper 3 gate commits while preserving Paper 5 C2a/topological authority and Paper 1 SPARC ownership.

### Evidence

`migration/PAPER3_LEGACY_INVENTORY.md`.

### Consequences

The original positive-`G_V` stabilization route is recorded failed; the distinct omega route remains supported pending review.

### Supersedes

None.

### Related gate

P3-FIERZ-01, P3-C6-01, P3-VEC-O1/O2/O3, P3-OMEGA-01.

### Related branch and files

`sync/legacy-vector-sector-migration`; migrated derivations, scripts, tests, and results.

## 2026-07-16 — Assign omega claims by kill-criterion ownership

### Decision

Paper 3 owns omega existence, health, and repulsive-kernel claims; `P5-OMEGA-01` owns quantitative topological stabilization. The omega induced-gravity contribution remains a Paper 3/Paper 2 dependency.

### Reason

A claim's home is the paper that owns its kill criterion.

### Evidence

PI-approved scope decision.

### Consequences

P3-C-006 is supported as an input claim; P3-C-007 remains proposed.

### Supersedes

None.

### Related gate

P3-OMEGA-01; P5-OMEGA-01.

### Related branch and files

`fix/audit-p3-2026-07-16`; `CLAIMS.md`, `MIGRATION.md`.

## 2026-07-16 — Correct the Fierz zero-vector inference

### Decision

Record that the chirally invariant scalar plus `(i gamma5)` pair has nonzero vector and axial Fierz coefficients, `|c_V|=1/2`; the earlier zero used `gamma5` without `i` and was not the chirally invariant operator.

### Reason

The migrated gate and independent reviewer both reproduce the standard Fierz table.

### Evidence

P3-FIERZ-01 and reviewer confirmation.

### Consequences

Supersedes the earlier zero inference and undermines the claim that cross-channel ratios cannot be Fierz-inherited and require a single-coupling economy postulate. Papers 2, 4, and 5 require PI-directed follow-up only.

### Supersedes

Earlier identically-zero V/A Fierz entry.

### Related gate

P3-FIERZ-01.

### Related branch and files

`fix/audit-p3-2026-07-16`; `MIGRATION.md`, Paper 3 v3.11 source.
