"""Measurement helpers and a common plotting style for the notebooks."""
import numpy as np
import matplotlib as mpl

# categorical palette (fixed order) and inks
C = dict(blue="#257de0", orange="#f47230", aqua="#00b894", yellow="#f2a600",
         magenta="#ee7fac", green="#008a17", violet="#6a4ce2", red="#ec4647",
         ink="#191919", ink2="#666666", grid="#e6e6e6")
SERIES = [C[k] for k in ("blue", "orange", "aqua", "yellow", "magenta", "green", "violet", "red")]
SEQ = ["#b6d5f8", "#84b9f3", "#519ced", "#257de0", "#1757ac", "#0e3d7e"]   # one hue, light -> dark


def style():
    mpl.rcParams.update({
        "figure.dpi": 110, "figure.facecolor": "white", "axes.facecolor": "white",
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.edgecolor": C["ink2"], "axes.labelcolor": C["ink2"], "axes.titlecolor": C["ink"],
        "xtick.color": C["ink2"], "ytick.color": C["ink2"], "text.color": C["ink"],
        "axes.titlesize": 10.5, "axes.titleweight": "bold", "axes.titlelocation": "left",
        "axes.labelsize": 9.5, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
        "legend.frameon": False, "legend.fontsize": 8.5, "lines.linewidth": 2.0,
        "axes.prop_cycle": mpl.cycler(color=SERIES), "axes.grid": False,
        "font.family": "sans-serif", "figure.constrained_layout.use": True,
    })


def passive(cell, amp=-0.005, where="soma"):
    """Input resistance (MOhm) and membrane time constant (ms) from a small current step."""
    r = cell.simulate(450, inject=[(where, 50, 400, amp)])
    v = r.v(where)
    dv = v[r.window(390, 400)].mean() - v[0]
    i0 = np.searchsorted(r.t, 50)
    tau = r.t[i0:][np.abs(v[i0:] - v[0]) >= np.abs(dv) * (1 - np.exp(-1))][0] - 50
    return dv / amp, tau


def epsp(res, where="soma"):
    """Amplitude (mV), 20-80 % rise time (ms), duration = integral/amplitude (ms),
    half-duration = time from peak to 50 % decay (ms)."""
    v = res.v(where) - res.v(where)[0]
    t = res.t
    pk = v.max(); ip = v.argmax()
    t20 = t[np.argmax(v >= 0.2 * pk)]; t80 = t[np.argmax(v >= 0.8 * pk)]
    after = np.where(v[ip:] <= pk / 2)[0]
    half = t[ip + after[0]] - t[ip] if len(after) else np.nan
    return dict(amp=pk, rise=t80 - t20, dur=np.trapezoid(v, t) / pk, half=half, t_peak=t[ip])


def classify(res):
    """'AP' (soma overshoots 0 mV), 'D-spike' (a dendritic compartment exceeds -20 mV, soma does not),
    else 'EPSP'."""
    cell = res.cell
    if res.v("soma").max() > 0:
        return "AP"
    if res.V[:, cell.idx(region="dend")].max() > -20:
        return "D-spike"
    return "EPSP"


def scan_spines(cell, ns, t0=20.0, T=300.0, dend_probe=None, **kw):
    """Activate the first n spines simultaneously for each n in ns; return a list of dict rows."""
    rows, single = [], None
    for n in ns:
        r = cell.simulate(T, glu={k: t0 for k in range(n)}, **kw)
        e = epsp(r)
        if single is None:
            single = e["amp"] / n
        probe = cell.spines[0].dend if dend_probe is None else cell.i(dend_probe)
        rows.append(dict(n=n, amp=e["amp"], oi=e["amp"] / (n * single), rise=e["rise"], half=e["half"],
                         latency=e["t_peak"] - t0, event=classify(r),
                         dvdt=np.gradient(r.v("soma"), r.t).max(),
                         spine_dff=r.dff_head(0).max(), dend_dff=r.dff(probe).max(), res=r))
    return rows


def summation_efficiency(cell, dts, t0=100.0, T=400.0, amp=1.0, dur=3.0, spine=0):
    """Pair a spine input with a somatic AP at intervals dt (ms; >0: input first) and return
    SE = peak dF/F (paired) / peak of the arithmetic sum of the two single responses."""
    syn = cell.simulate(T, glu={spine: t0})
    ap = cell.simulate(T, inject=[("soma", t0, t0 + dur, amp)])
    ds, da, t = syn.dff_head(spine), ap.dff_head(spine), syn.t
    step = t[1] - t[0]
    se, traces = [], {}
    for dt in dts:
        tg, ta = (t0, t0 + dt) if dt >= 0 else (t0 - dt, t0)
        p = cell.simulate(T, glu={spine: tg}, inject=[("soma", ta, ta + dur, amp)])
        sg, sa = int(round((tg - t0) / step)), int(round((ta - t0) / step))
        a = np.roll(ds, sg); a[:sg] = 0
        b = np.roll(da, sa); b[:sa] = 0
        se.append(p.dff_head(spine).max() / (a + b).max())
        traces[dt] = (p, a + b)
    return np.array(se), traces, syn, ap


def after_depolarisation(res, delay=15.0):
    """Level (mV above rest) `delay` ms after the last somatic spike, and its half-duration (ms)."""
    v, t = res.v("soma"), res.t
    pk = np.where((v[1:-1] > v[:-2]) & (v[1:-1] >= v[2:]) & (v[1:-1] > 0))[0] + 1
    if len(pk) == 0:
        return dict(n_spikes=0, level=np.nan, half=np.nan)
    i0 = min(pk[-1] + int(delay / (t[1] - t[0])), len(t) - 2)
    lvl = v[i0] - v[0]
    below = np.where(v[i0:] - v[0] <= lvl / 2)[0]
    return dict(n_spikes=len(pk), level=lvl, half=(t[i0 + below[0]] - t[i0]) if len(below) else np.nan)
