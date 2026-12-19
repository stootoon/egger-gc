"""Cell builders.

`aghvami2019()` reproduces the geometry and conductance densities of the
published single-spine model (Aghvami et al. 2019; ModelDB 244687, notebook
"Basic Case"): soma + one tapering 260 um dendrite + one spine at ~105 um.
"""
from .core import Cell

# densities of the published model (S/cm^2); pump in mol/cm^2
DEND = dict(gpas=6e-4, epas=-85.0, gna=0.5, gk=0.01, gcat=0.0003, gcan=0.0005, pump=2e-11)
HEAD = dict(gpas=2e-4, epas=-85.0, gna=0.5, gk=0.01, gcat=0.00015, gcan=0.0004, pump=2.2e-11)


def aghvami2019(n_spines=1, spine_sections=None, dye=True, nseg=1):
    """Published single-dendrite GC model.

    n_spines        number of explicit spines (the paper uses 1)
    spine_sections  dendritic section numbers (1..26) carrying the spines;
                    default: consecutive sections starting at 11, as in the published code
    dye             include 100 uM OGB-1 (True, as in the experiments) or not
    nseg            compartments per 10 um dendritic section
    """
    cell = Cell()
    if not dye:
        cell.dye_total = 0.0
    cell.add("soma", "soma", 10.0, 10.0, **DEND)
    sec_last = {0: 0}
    sec_mid = {}
    prev = 0
    for i in range(1, 27):
        if i <= 10:
            d = 2.35 - (i - 1) * ((2.35 - 1.7) / 9)
        else:
            d = 1.7 - (i - 10) * ((1.7 - 1.2) / 16)
        for s in range(nseg):
            prev = cell.add(f"d{i}" if nseg == 1 else f"d{i}.{s}", "dend", 10.0 / nseg, d,
                            parent=prev, **DEND)
            if s == nseg // 2:
                sec_mid[i] = prev
    if spine_sections is None:
        spine_sections = [11 + j for j in range(n_spines)]
    for sec in spine_sections:
        cell.add_spine(sec_mid[sec], head=HEAD)
    return cell


def branched_gc(n_branches=3, trunk_L=100.0, branch_L=100.0, seg=10.0,
                d_soma=8.0, d_trunk=(1.6, 1.2), d_branch=0.9,
                v_rest=-80.0, Rm=27000.0, Ra=200.0,
                gna_soma=0.5, gna_trunk=0.5, gna_branch=0.5, sh_soma=5.0, sh_dend=5.0,
                gk=0.01, gcat=0.0003, gcan=0.0005,
                n_spines_total=200, dye=True, sh_cat=0.0):
    """A branched GC for the multi-spine experiments of Mueller & Egger (2020).

    soma -- apical trunk (trunk_L) -- n_branches spiny branches in the EPL (branch_L each).

    The ~200 spines of a GC that are *not* modelled explicitly are folded into the
    branch membrane (capacitance and leak) through the area factor `sf`; spines that
    are stimulated are added explicitly with `add_spines`.
    """
    cell = Cell(v_init=v_rest, sh_cat=sh_cat)
    if not dye:
        cell.dye_total = 0.0
    gpas = 1.0 / Rm
    base = dict(gpas=gpas, epas=v_rest, gk=gk, gcat=gcat, gcan=gcan, pump=2e-11, Ra=Ra)
    cell.add("soma", "soma", d_soma, d_soma, gna=gna_soma, sh_na=sh_soma, branch="soma", **base)
    prev = 0
    nt = int(round(trunk_L / seg))
    for i in range(nt):
        d = d_trunk[0] + (d_trunk[1] - d_trunk[0]) * i / max(nt - 1, 1)
        prev = cell.add(f"trunk{i}", "dend", seg, d, parent=prev, gna=gna_trunk, sh_na=sh_dend,
                        branch="trunk", **base)
    fork = prev
    nb = int(round(branch_L / seg))
    spine_area = 3.14159 * 1.0 * 1.0 + 3.14159 * 0.3 * 2.5     # head + neck, um^2
    branch_area = n_branches * branch_L * 3.14159 * d_branch
    sf = 1.0 + n_spines_total * spine_area / branch_area
    for b in range(n_branches):
        prev = fork
        for i in range(nb):
            prev = cell.add(f"b{b}.{i}", "dend", seg, d_branch, parent=prev, gna=gna_branch, sh_na=sh_dend,
                            branch=f"b{b}", sf=sf, **base)
    return cell


def add_spines(cell, where, head=None, **kw):
    """Add explicit spines.  `where` is a list of compartment names (e.g. 'b0.3')."""
    head = dict(HEAD if head is None else head)
    head["epas"] = cell.v_init
    return [cell.add_spine(cell.i(w), head=head, **kw) for w in where]


# ---------------------------------------------------------------------------
# The "extended" cell used for the multi-spine notebooks.
#
# Starting point: the published single-spine parameters.  What had to change, and why,
# is documented in notebooks/06 and in MODEL.md.  In short: a realistic membrane
# (Rin ~1 GOhm, tau ~30 ms; Egger et al. 2003) makes the published densities far too
# excitable, so (i) branch Nav is confined to a 30-um "hot zone" on each branch
# (speculated by Mueller & Egger 2020) with a weakly excitable trunk that still lets
# somatic APs back-propagate, (ii) the K conductance is raised,
# (iii) the NMDAR component is enlarged and the neck resistance doubled so that the
# unitary EPSP is ~2 mV and TTX-insensitive in amplitude (Bywalez et al. 2015).
# ---------------------------------------------------------------------------
EXT_SPINE = dict(gampa=1500.0, gnmda=2400.0, fca=0.007, neck_Ra=9.8e3)
EXT_HEAD = dict(gpas=1.0 / 33000.0, gna=0.5, gk=0.15, gcat=0.00015, gcan=0.0004, pump=2.2e-11)


def extended_gc(spine_sites=(), hot=0.06, hot_zone=(4, 5, 6), gna_trunk=0.05, gna_soma=0.15, sh_soma=5.0,
                gk=0.04, gcat=3e-4, sh_cat=0.0, dye=True, **kw):
    """Branched GC tuned to the multi-spine data of Mueller & Egger (2020).

    spine_sites : compartment names carrying explicit spines, e.g. ['b0.3', 'b0.3', 'b0.4', ...]
                  (`clustered_sites(n)` gives the default cluster on branch 0).
    """
    geom = dict(n_branches=4, branch_L=120.0, Rm=33000.0, d_branch=0.7, d_trunk=(1.2, 0.9))
    geom.update(kw)
    cell = branched_gc(gna_branch=0.0, gna_trunk=gna_trunk, gna_soma=gna_soma, sh_soma=sh_soma,
                       gk=gk, gcat=gcat, sh_cat=sh_cat, dye=dye, **geom)
    for c in cell.comps:
        if c.region == "dend" and c.name.startswith("b") and int(c.name.split(".")[1]) in hot_zone:
            c.gna = hot
    if len(spine_sites):
        add_spines(cell, list(spine_sites), head=EXT_HEAD, **EXT_SPINE)
    return cell


def clustered_sites(n=12, branch=0, start=3, per_comp=2):
    """n spine sites packed `per_comp` per 10-um compartment on one branch (~60 um for 12 spines)."""
    return [f"b{branch}.{start + i // per_comp}" for i in range(n)]


def distributed_sites(n=12, n_branches=4, start=3, per_comp=1):
    """n spine sites dealt round-robin across branches."""
    return [f"b{i % n_branches}.{start + (i // n_branches) // per_comp}" for i in range(n)]
