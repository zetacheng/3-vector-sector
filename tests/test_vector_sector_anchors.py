import csv
from pathlib import Path

import numpy as np
import sympy as sp

from scripts.c6_gate import GV, cGW, paper3_C6, walecka_regression
from scripts.omega_dynamization import (
    PiT_single,
    gw_and_coupling,
    mass_and_pole,
    static_kernel,
    ward_check,
)
from scripts.u3_fierz_gate import (
    build_dirac_basis,
    build_flavor,
    dirac_completeness,
    flavor_completeness,
    full_reconstruction,
)

OMEGA_M = 0.30
OMEGA_NMULT = 6
OMEGA_G0 = 20.0
OMEGA_QS = np.array([1e-3, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.45, 0.60])
ROOT = Path(__file__).resolve().parents[1]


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


def test_omega_regeneration_matches_archive_with_portable_tolerances(tmp_path) -> None:
    """Analytic/quadrature columns use rtol=1e-12; QMC uses 1e-6 because
    floating-point reduction order varies by platform, far below its sampling error."""
    from scripts.omega_dynamization import main

    main(str(tmp_path))
    raw = ROOT / "results" / "omega-dynamization" / "raw"
    qmc_columns = {"Z_qmc", "c0_artifact"}
    for name in ("omega_dyn_Zomega.csv", "omega_dyn_D00.csv", "omega_dyn_energy.csv"):
        with (
            (raw / name).open(newline="") as archived,
            (tmp_path / name).open(newline="") as regenerated,
        ):
            old_rows = list(csv.DictReader(archived))
            new_rows = list(csv.DictReader(regenerated))
        assert len(old_rows) == len(new_rows)
        for old, new in zip(old_rows, new_rows):
            for column, old_value in old.items():
                tolerance = 1e-6 if column in qmc_columns else 1e-12
                assert np.isclose(float(new[column]), float(old_value), rtol=tolerance, atol=0)


def test_omega_regeneration_tolerance_rejects_one_percent_mutation() -> None:
    baseline = OMEGA_NMULT * PiT_single(0.0, OMEGA_M, 4.0)
    assert not np.isclose(baseline * 1.01, baseline, rtol=1e-12, atol=0)
