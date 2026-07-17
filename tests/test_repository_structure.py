import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    "README.md",
    "PROGRESS.md",
    "GATES.md",
    "DECISION_LOG.md",
    "ROADMAP.md",
    "CLAIMS.md",
    "HANDOFF.md",
    "AGENTS.md",
    "CONVENTIONS.md",
    "CITATION.cff",
    "LICENSE",
    ".gitignore",
    "pyproject.toml",
    "Makefile",
    "paper/README.md",
    "paper/figures/.gitkeep",
    "derivations/README.md",
    "scripts/README.md",
    "tests/README.md",
    "results/README.md",
    "results/raw/.gitkeep",
    "results/processed/.gitkeep",
    "results/figures/.gitkeep",
    "reviews/README.md",
    "reviews/chatgpt/.gitkeep",
    "reviews/claude/.gitkeep",
    "archive/README.md",
    "docs/RESEARCH_WORKFLOW.md",
    "docs/RESULT_SCHEMA.md",
    "docs/BRANCHING_POLICY.md",
    ".github/pull_request_template.md",
    ".github/ISSUE_TEMPLATE/gate.yml",
    ".github/ISSUE_TEMPLATE/bug.yml",
    ".github/ISSUE_TEMPLATE/paper-sync.yml",
    ".github/workflows/ci.yml",
)

REQUIRED_DIRECTORIES = (
    "paper",
    "paper/figures",
    "derivations",
    "scripts",
    "tests",
    "results",
    "results/raw",
    "results/processed",
    "results/figures",
    "reviews",
    "reviews/chatgpt",
    "reviews/claude",
    "archive",
    "docs",
    ".github",
    ".github/ISSUE_TEMPLATE",
    ".github/workflows",
)


def test_required_files_exist() -> None:
    missing = [path for path in REQUIRED_FILES if not (ROOT / path).is_file()]
    assert not missing, f"Missing required files: {missing}"


def test_required_directories_exist() -> None:
    missing = [path for path in REQUIRED_DIRECTORIES if not (ROOT / path).is_dir()]
    assert not missing, f"Missing required directories: {missing}"


def test_claimed_gates_are_registered() -> None:
    claims = (ROOT / "CLAIMS.md").read_text(encoding="utf-8")
    gates = (ROOT / "GATES.md").read_text(encoding="utf-8")
    cited = set()
    for row in claims.splitlines():
        if not row.startswith("| P3-"):
            continue
        cited.update(
            item.strip() for item in row.split("|")[5].split(",") if item.strip() != "None"
        )
    headings = set(re.findall(r"^## (P3-[A-Z0-9-]+)", gates, flags=re.MULTILINE))
    assert cited <= headings, f"Dangling gate references: {sorted(cited - headings)}"
