"""gcmodel -- a small compartmental model of the olfactory-bulb granule cell and its
reciprocal spine, built from the work of Veronica Egger's laboratory (see MODEL.md)."""
from .core import Cell, Result, dff_lookup
from .morphology import (aghvami2019, branched_gc, extended_gc, add_spines,
                         clustered_sites, distributed_sites)
from . import channels, analysis, release
