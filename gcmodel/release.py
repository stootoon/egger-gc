"""A deliberately simple, explicitly phenomenological read-out of GABA release
from the reciprocal spine.

Lage-Rupprecht et al. (2020, eLife) measured, with single-spine glutamate uncaging while
recording from the mitral cell, a release probability of ~0.34 per stimulation, reduced to
0.17 of control by TTX, to 0.08 by omega-conotoxin MVIIC (N/P/Q-type Cav) and to 0.22 by APV;
and they found NMDARs next to the GABAergic active zone.  Their interpretation: Ca entering
through HVA channels (gated by the spine spike) and through NMDARs *cooperate* at the release
site.

The minimal way to write "cooperate" is a shared Ca sensor with a steep (4th-power) Ca
dependence, as at conventional terminals (general consensus; no specific citation used):

    ca_site(t) = I_HVA(t) + rho * I_NMDA,Ca(t)          (pA; local Ca at the sensor)
    P_release  = 1 - exp( -k * integral ca_site(t)^n dt ),   n = 4

Two free numbers: `k` (calibrated so a control input gives P = 0.34) and `rho` (how strongly
NMDAR Ca couples to the sensor relative to HVA Ca; fitted to the APV result).  The TTX and
conotoxin results are then *predictions*.  This is a hypothesis generator, not a release model.
"""
import numpy as np
from scipy.optimize import brentq


def site_integral(res, rho=1.0, n=4.0, spine=0, window=None):
    cell = res.cell
    sp = cell.spines[spine]
    hva = np.clip(-res.ican[:, sp.head] * 1e3, 0, None)        # pA, inward positive
    nmda = np.clip(-res.icanmda[:, sp.syn] * 1e3, 0, None)
    m = np.ones_like(res.t, dtype=bool) if window is None else res.window(*window)
    return np.trapezoid(((hva + rho * nmda) ** n)[m], res.t[m])


def calibrate(res_control, rho=1.0, n=4.0, spine=0, p_control=0.34):
    """k such that the control stimulus releases with probability p_control."""
    return -np.log(1.0 - p_control) / site_integral(res_control, rho, n, spine)


def p_release(res, k, rho=1.0, n=4.0, spine=0, window=None):
    return 1.0 - np.exp(-k * site_integral(res, rho, n, spine, window))


def fit_rho(res_control, res_apv, target_ratio=0.22, n=4.0, spine=0, p_control=0.34):
    """rho such that P(APV)/P(control) = target_ratio.  Returns (rho, k)."""
    def err(log_rho):
        rho = 10 ** log_rho
        k = calibrate(res_control, rho, n, spine, p_control)
        return p_release(res_apv, k, rho, n, spine) / p_control - target_ratio
    lr = brentq(err, -3, 3)
    rho = 10 ** lr
    return rho, calibrate(res_control, rho, n, spine, p_control)
