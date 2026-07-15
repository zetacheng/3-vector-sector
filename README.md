# 3-vector-sector

Paper 3 — **Vector Sector and Emergent Interactions**

Core scientific responsibility: four-fermion vector channels, RPA poles, Newton coupling relations, singlet vector and omega sector.

This repository contains one paper only. Material belonging to the other papers in the programme must remain in their own repositories.

## Current status

`INFRASTRUCTURE INITIALIZED`

Historical scientific progress will be imported separately. No scientific results or claims are established by this initialization.

## Roles

- **ChatGPT:** conceptual discussion, physical interpretation, analytic derivation planning, gate design, calculation specifications, and identification of assumptions and competing interpretations. ChatGPT does not certify numerical results.
- **Codex:** repository maintenance, symbolic and numerical implementation, tests, regression anchors, reproducibility, result files, and branch/commit discipline. Codex must not promote a result into a paper claim without review.
- **Claude:** independent reviewer/discriminator; reviews derivations and results, decides whether a gate passes, identifies overclaims, and updates the paper only after results are accepted.
- **User / Principal Investigator:** owns the physical programme, approves assumptions, gates, and scope changes, accepts or rejects final verdicts, and decides when paper text may be updated.

## Directory guide

- `paper/`: paper source and paper-specific figures after historical import.
- `derivations/`: pre-implementation analytic derivation notes.
- `scripts/`: reproducible symbolic and numerical implementations.
- `tests/`: repository, unit, and regression tests.
- `results/`: immutable raw outputs and provenance-tracked processed artifacts.
- `reviews/`: independent review records.
- `archive/`: preserved retired routes and historical material.
- `docs/`: workflow, schema, and branching policies.

## Standard gate workflow

1. ChatGPT and the Principal Investigator define the scientific question, assumptions, anchors, kill criterion, and calculation specification.
2. A derivation note is committed before production implementation.
3. Codex implements the calculation, tests, regression anchors, and reproducible result artifacts on one gate branch.
4. Claude independently reviews the derivation and results and records a gate verdict.
5. The Principal Investigator accepts or rejects the verdict and authorizes any paper update.

## Reproducibility commands

```text
make check
make test
make lint
make structure
```

> **Warning:** no result is accepted merely because code runs. Acceptance requires analytic and regression anchors, tests, stored outputs, provenance, and independent review.
