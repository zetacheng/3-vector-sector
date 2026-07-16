import sympy as sp

from scripts.c6_gate import GV, cGW, paper3_C6, walecka_regression
from scripts.u3_fierz_gate import (
    build_dirac_basis,
    build_flavor,
    dirac_completeness,
    flavor_completeness,
    full_reconstruction,
)


def test_u3_fierz_completeness_and_reconstruction() -> None:
    basis = build_dirac_basis()
    flavor = build_flavor()
    assert dirac_completeness(basis) < 1e-12
    assert flavor_completeness(flavor) < 1e-12
    _, residual = full_reconstruction(basis, flavor)
    assert residual < 1e-12


def test_c6_static_sign_and_walecka_anchor() -> None:
    assert walecka_regression()["repulsion"]
    assert sp.simplify(paper3_C6()["C6"] + GV * cGW**2 / 2) == 0


def test_static_sign_mutation_is_detected() -> None:
    assert sp.simplify(-paper3_C6()["C6"] + GV * cGW**2 / 2) != 0
