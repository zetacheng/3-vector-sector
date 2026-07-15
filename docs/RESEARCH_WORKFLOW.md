# Research Workflow

## Scope

This repository contains Paper 3 only. Historical content will be imported separately and must be audited before it is treated as current.

## Roles

### ChatGPT

ChatGPT handles conceptual discussion, physical interpretation, analytic derivation planning, gate design, preparation of calculation specifications, and identification of assumptions and competing interpretations. ChatGPT does not certify numerical results.

### Codex

Codex handles repository maintenance, symbolic and numerical implementation, tests, regression anchors, reproducibility, result files, and branch and commit discipline. Codex must not promote a result into a paper claim without review.

### Claude

Claude acts as independent reviewer/discriminator, reviews derivations and results, issues a verdict on whether a gate passes, identifies overclaims, and updates the paper only after results are accepted.

### User / Principal Investigator

The Principal Investigator owns the physical programme, approves assumptions, gates, and scope changes, accepts or rejects final verdicts, and decides when paper text may be updated.

## Standard gate workflow

1. Register a proposed gate in `GATES.md`.
2. Lock scope, assumptions, conventions, inputs, analytic anchors, regression anchors, and kill criterion.
3. Commit a complete derivation note before production code.
4. Implement on a dedicated `gate/<gate-name>` branch.
5. Store immutable raw outputs and provenance-tracked processed results.
6. Run tests and reproduce all registered anchors.
7. Obtain an independent Claude review and record its verdict.
8. Obtain Principal Investigator acceptance or rejection.
9. Update `CLAIMS.md`, `PROGRESS.md`, and the decision log without erasing failed routes.
10. Update paper source only when reviewer acceptance and Principal Investigator authorization are recorded.

Code execution alone never establishes a scientific result.
