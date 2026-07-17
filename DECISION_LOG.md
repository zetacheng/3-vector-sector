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
