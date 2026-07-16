import sympy as sp
import numpy as np

from scripts.c6_gate import GV, cGW, paper3_C6, walecka_regression
from scripts.u3_fierz_gate import (
    build_dirac_basis,
    build_flavor,
    dirac_completeness,
    flavor_completeness,
    full_reconstruction,
)
from scripts.omega_dynamization import (
    PiT_single,
    gw_and_coupling,
    mass_and_pole,
    static_kernel,
    ward_check,
)


OMEGA_M = 0.30
OMEGA_NMULT = 6
OMEGA_G0 = 20.0
OMEGA_QS = np.array([1e-3, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.45, 0.60])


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


def test_omega_kinetic_anchor_and_cutoff_stability() -> None:
    values = {
        lam: OMEGA_NMULT * PiT_single(0.0, OMEGA_M, lam) for lam in (2.0, 4.0)
    }
    assert values[2.0] > 0
    assert values[4.0] > 0
    assert np.isclose(values[4.0], 0.26245, rtol=3e-4, atol=1e-6)


def test_omega_pole_coupling_and_static_kernel_anchors() -> None:
    pole = mass_and_pole(OMEGA_M, 4.0, OMEGA_NMULT, OMEGA_G0)
    assert pole["Mw2"] > 0
    assert np.isclose(pole["Mw2"], (1 / OMEGA_G0) / pole["Z"])
    assert pole["below"]
    assert pole["Zpole"] > 0
    coupling = gw_and_coupling(pole["Z"])
    assert np.isclose(coupling["cGW"], 1.0, rtol=2e-3, atol=1e-6)
    assert np.isclose(coupling["g_omegaB"], 1.94964, rtol=3e-4, atol=1e-6)
    rows = static_kernel(OMEGA_M, 4.0, OMEGA_NMULT, OMEGA_G0, OMEGA_QS)
    assert all(denominator > 0 and d00 > 0 for _, _, denominator, d00 in rows)


def test_omega_polarization_mutation_is_detected() -> None:
    z = OMEGA_NMULT * PiT_single(0.0, OMEGA_M, 4.0)
    mutated_z = -z
    assert not (mutated_z > 0)


def test_omega_transversality_anchor() -> None:
    ward = ward_check(OMEGA_M, 4.0, nmc=20_000, seed=11)
    assert ward["PiL_analytic"] == 0.0
    assert ward["fit_resid"] < 2e-6
