"""Voltage-gated channel kinetics for the granule-cell model.

All rate functions are transcribed from the NEURON mechanisms distributed with
Aghvami et al. (2019, J Neurosci 39:584), ModelDB entry 244687:

    nax    (naxn.mod)    axonal Na+ channel, Migliore 1997/2002          m^3 h
    kamt   (kamt.mod)    A-type K+ channel, Migliore 2002 after Wang 1996  m h
    cat    (cathem.mod)  T-type (LVA) Ca2+ channel, Hemond et al. 2008     m^2 h, GHK
    can    (can2hem.mod) N-type (HVA) Ca2+ channel, Hemond et al. 2008     m^2 h h2(cai), GHK

Units: mV, ms.  Each function returns (m_inf, tau_m, h_inf, tau_h).
The temperature factors are evaluated for the model temperature (22 C by
default, i.e. the room temperature at which almost all the Egger-lab data were
recorded) and passed in as `qt`.

The functions are numba-compiled so they can be called from the integrator,
but they are also ordinary Python-callable functions that the notebooks use
to plot activation curves.
"""
import numpy as np
from numba import njit

CELSIUS = 22.0

# ---- temperature factors at 22 C, exactly as the mod files compute them ----
QT_NAX = 2.0 ** ((CELSIUS - 24.0) / 10.0)
QT_KAMT = 3.0 ** ((CELSIUS - 24.0) / 10.0)
QT_CAT = 3.0 ** ((CELSIUS - 25.0) / 10.0)   # q10 set to 3 in the published notebook
QT_CAN = 3.0 ** ((CELSIUS - 25.0) / 10.0)   # q10 set to 3 in the published notebook
A0M_CAT = 0.055633   # set in the published notebook "to adjust the opening rate"
A0M_CAN = 0.331432   # (this is what gives the fast deactivation discussed in the paper)

E_NA = 50.0     # NEURON default, not overridden in the published model
E_K = -77.0     # NEURON default
CAO = 2.0       # mM
KTF = (25.0 / 293.15) * (CELSIUS + 273.15)   # mV, as in the Ca channel mod files


@njit(cache=True)
def _trap0(v, th, a, q):
    if abs(v - th) > 1e-6:
        return a * (v - th) / (1.0 - np.exp(-(v - th) / q))
    return a * q


@njit(cache=True)
def nax_rates(v, sh=5.0, qt=QT_NAX):
    tha, qa, Ra, Rb = -30.0, 7.2, 0.4, 0.124
    thi1, thi2, qd, qg = -45.0, -45.0, 1.5, 1.5
    Rg, Rd = 0.01, 0.03
    thinf, qinf = -50.0, 4.0
    mmin, hmin = 0.02, 0.5
    a = _trap0(v, tha + sh, Ra, qa)
    b = _trap0(-v, -tha - sh, Rb, qa)
    mtau = max(1.0 / (a + b) / qt, mmin)
    minf = a / (a + b)
    a = _trap0(v, thi1 + sh, Rd, qd)
    b = _trap0(-v, -thi2 - sh, Rg, qg)
    htau = max(1.0 / (a + b) / qt, hmin)
    hinf = 1.0 / (1.0 + np.exp((v - thinf - sh) / qinf))
    return minf, mtau, hinf, htau


@njit(cache=True)
def kamt_rates(v, qt=QT_KAMT):
    a0m, vhalfm, zetam, gmm = 0.04, -45.0, 0.1, 0.75
    a0h, vhalfh, zetah, gmh = 0.018, -70.0, 0.2, 0.99
    sha, shi = 9.9, 5.7
    minf = 1.0 / (1.0 + np.exp(-(v - sha - 7.6) / 14.0))
    mtau = np.exp(zetam * gmm * (v - vhalfm)) / (qt * a0m * (1.0 + np.exp(zetam * (v - vhalfm))))
    hinf = 1.0 / (1.0 + np.exp((v - shi + 47.4) / 6.0))
    htau = np.exp(zetah * gmh * (v - vhalfh)) / (qt * a0h * (1.0 + np.exp(zetah * (v - vhalfh))))
    return minf, mtau, hinf, htau


@njit(cache=True)
def cat_rates(v, qt=QT_CAT, a0m=A0M_CAT):
    zetah, vhalfh, gmh, a0h = 3.5, -75.0, 0.6, 0.015
    zetam, vhalfm, gmm = 2.0, -28.0, 0.1
    mmin, hmin = 0.2, 10.0
    x = -v + 19.26
    if abs(x) < 1e-6:
        a = 0.2 * 10.0
    else:
        a = 0.2 * x / (np.exp(x / 10.0) - 1.0)
    b = 0.009 * np.exp(-v / 22.03)
    minf = a / (a + b)
    mtau = np.exp(0.0378 * zetam * gmm * (v - vhalfm)) / (qt * a0m * (1.0 + np.exp(0.0378 * zetam * (v - vhalfm))))
    mtau = max(mtau, mmin)
    a = 1.0e-6 * np.exp(-v / 16.26)
    b = 1.0 / (np.exp((-v + 29.79) / 10.0) + 1.0)
    hinf = a / (a + b)
    htau = np.exp(0.0378 * zetah * gmh * (v - vhalfh)) / (a0h * (1.0 + np.exp(0.0378 * zetah * (v - vhalfh))))
    htau = max(htau, hmin)
    return minf, mtau, hinf, htau


@njit(cache=True)
def can_rates(v, qt=QT_CAN, a0m=A0M_CAN):
    zetam, vhalfm, gmm = 2.0, -14.0, 0.1
    mmin = 0.2
    x = -v + 19.88
    if abs(x) < 1e-6:
        a = 0.1967 * 10.0
    else:
        a = 0.1967 * x / (np.exp(x / 10.0) - 1.0)
    b = 0.046 * np.exp(-v / 20.73)
    minf = a / (a + b)
    mtau = np.exp(0.0378 * zetam * gmm * (v - vhalfm)) / (qt * a0m * (1.0 + np.exp(0.0378 * zetam * (v - vhalfm))))
    mtau = max(mtau, mmin / qt)
    a = 1.6e-4 * np.exp(-v / 48.4)
    b = 1.0 / (np.exp((-v + 39.0) / 10.0) + 1.0)
    hinf = a / (a + b)
    htau = 80.0
    return minf, mtau, hinf, htau


@njit(cache=True)
def ghk(v, ci, co=CAO):
    """GHK 'driving force' (mV) used by both Ca2+ channel models.  Negative = inward."""
    f = KTF / 2.0
    nu = v / f
    if abs(nu) < 1e-4:
        e = 1.0 - nu / 2.0
    else:
        e = nu / (np.exp(nu) - 1.0)
    return -f * (1.0 - (ci / co) * np.exp(nu)) * e


@njit(cache=True)
def mg_block(v, mg=1.0):
    """Jahr & Stevens (1990) voltage-dependent Mg2+ unblock of the NMDAR."""
    return 1.0 / (1.0 + np.exp(-0.062 * v) * (mg / 3.57))


def curves(v):
    """Steady-state curves and time constants on a voltage grid (for plotting)."""
    v = np.atleast_1d(np.asarray(v, dtype=float))
    out = {}
    for name, fn in (("nax", nax_rates), ("kamt", kamt_rates), ("cat", cat_rates), ("can", can_rates)):
        arr = np.array([fn(x) for x in v])
        out[name] = dict(minf=arr[:, 0], mtau=arr[:, 1], hinf=arr[:, 2], htau=arr[:, 3])
    out["mg"] = np.array([mg_block(x) for x in v])
    return out
