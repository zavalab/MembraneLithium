"""Shared figure style for the manuscript: grayscale + Wisconsin red, Fira Sans font.

Import this module at the top of a plotting notebook (``import uwstyle``). It
1. registers the Fira Sans fonts shipped with TeX Live,
2. sets a grayscale + UW red color cycle and two colormaps, ``uw_seq`` and ``uw_div``,
3. patches ``Figure.savefig`` so that, whatever the canvas size, text prints at
   consistent sizes once the figure is scaled to its width in the paper.

Authors: Jadiel Lopez-Gonzalez, Rahul Sujanani, Victor M. Zavala
Department of Chemical & Biological Engineering, University of Wisconsin-Madison,
1415 Engineering Drive, Madison, WI 53706, USA. Corresponding author: victor.zavala@wisc.edu
Companion to "Nanofiltration Membrane Performance Targets for Lithium Recovery from
Produced Water and Geothermal Brine".
"""
import glob
import os
import re

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.figure import Figure
from matplotlib.text import Text

# ---------------------------------------------------------------- palette
UW_RED = "#C5050C"      # Wisconsin red
DARK_RED = "#7A0307"
LIGHT_RED = "#E8898C"
BLACK = "#1A1A1A"
DARK_GRAY = "#4D4D4D"
MID_GRAY = "#8C8C8C"
LIGHT_GRAY = "#C8C8C8"
PALE_GRAY = "#EDEDED"
CYCLE = [DARK_GRAY, UW_RED, MID_GRAY, BLACK, LIGHT_RED, LIGHT_GRAY, DARK_RED]

# sequential: pale gray -> gray -> UW red -> dark red
SEQ = LinearSegmentedColormap.from_list(
    "uw_seq", [PALE_GRAY, LIGHT_GRAY, MID_GRAY, UW_RED, DARK_RED])
# diverging: dark gray <- white -> UW red
DIV = LinearSegmentedColormap.from_list("uw_div", [DARK_GRAY, "#FFFFFF", UW_RED])
# ordered categories on white backgrounds (e.g., number of NF stages): every level stays visible
STAGE = LinearSegmentedColormap.from_list("uw_stage", ["#B3B3B3", "#5E5E5E", UW_RED, DARK_RED])
for cm in (SEQ, DIV, STAGE, SEQ.reversed(), DIV.reversed(), STAGE.reversed()):
    if cm.name not in mpl.colormaps:
        mpl.colormaps.register(cm)

# ---------------------------------------------------------------- font
_FONT_DIRS = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts"),   # shipped with the repository
              *glob.glob("/usr/local/texlive/*/texmf-dist/fonts/opentype/public/fira")]
for f in [f for d in _FONT_DIRS for f in glob.glob(os.path.join(d, "FiraSans-*.otf"))]:
    font_manager.fontManager.addfont(f)
FONT = "Fira Sans"

RC = {
    # notebooks set font.family to "serif" later, so both families point to Fira Sans
    "font.family": "sans-serif",
    "font.sans-serif": [FONT, "DejaVu Sans"],
    "font.serif": [FONT, "DejaVu Sans"],
    "mathtext.fontset": "cm",         # Computer Modern math, as in the manuscript equations
    "axes.prop_cycle": mpl.cycler(color=CYCLE),
    "axes.edgecolor": BLACK,
    "axes.labelcolor": BLACK,
    "xtick.color": BLACK,
    "ytick.color": BLACK,
    "text.color": BLACK,
    "image.cmap": "uw_seq",
    "legend.frameon": False,
    "savefig.dpi": 600,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
}
mpl.rcParams.update(RC)

# ---------------------------------------------------------------- printed sizes
TEXT_WIDTH_IN = 6.7  # manuscript text width (letter paper, 0.9 in margins)
# fraction of the text width at which each figure is included (default 1.0)
PRINT_FRACTION = {
    "SaltonSea_TierViabilityClassification": 0.6,
    "Li_CF": 0.8,
}
PT = {"tick": 9.0, "label": 10.0, "legend": 9.0, "title": 10.5,
      "panel": 11.0, "annot": 8.5, "suptitle": 11.0}

# ---------------------------------------------------------------- word descriptions for symbol-only axis labels
_IONS = {"Li": "Li", "Na": "Na", "K": "K", "Mg": "Mg", "Ca": "Ca"}


def _norm(s):
    """Strip math markup so labels written in different ways map to one key."""
    s = s.strip().strip("$")
    s = re.sub(r"\\mathrm\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\[,;!]|\\ ", "", s)
    return s.replace("{", "").replace("}", "").replace(" ", "")


def describe(label):
    """Return 'description, symbol (unit)' for a label that is only a symbol; otherwise the label."""
    raw = label.strip()
    words = {"Feasible fraction": "Probability of feasibility (%)",
             "Purity-feasible fraction": "Probability of meeting purity (%)",
             "NF stages": "Number of NF stages, $n_s$ (–)", "NF Stages": "Number of NF stages, $n_s$ (–)",
             "Number of NF stages": "Number of NF stages, $n_s$ (–)", "n_stages": "Number of NF stages, $n_s$ (–)",
             "NF unit": "NF stage, $k$ (–)", "NF Unit Number": "NF stage, $k$ (–)",
             "Sample count": "Probability (–)", "Sample Count": "Probability (–)",
             "Number of samples": "Probability (–)", "Count": "Probability (–)",
             "Count (samples)": "Probability (–)"}
    if raw in words:
        return words[raw]
    if not (raw.startswith("$") and raw.endswith("$")):
        return label
    k = _norm(raw)
    for ion in _IONS:
        if k in (f"R_{ion}",):
            return f"{ion} rejection, {raw} (–)"
        if k in (f"R^1_{ion}", f"R_{ion},1"):
            return f"First-stage {ion} rejection, {raw} (–)"
        if k in (f"R^last_{ion}", f"R_{ion},last"):
            return f"Last-stage {ion} rejection, {raw} (–)"
        if k in (f"R_cum,{ion}",):
            return f"Global {ion} rejection, {raw} (–)"
        if k == f"CP_{ion}":
            return f"{ion} polarization\nmodulus, {raw} (–)"
        if k in (f"SF^global_Li/{ion}", f"SF_cum,Li/{ion}"):
            return f"Global Li/{ion} separation factor, {raw} (–)"
    table = {
        "Y": "Volume recovery, $Y$ (–)",
        "J_w": "Water flux, $J_w$ (L m$^{-2}$ h$^{-1}$)",
        "C_retentate/C_brine": "Retentate/brine\nconcentration ratio (–)",
        "C^last_Li,p/C^1_Li,f": "Li concentration factor, " + raw + " (–)",
        "C_Li,perm,last/C_Li,feed,1": "Li concentration factor, " + raw + " (–)",
    }
    return table.get(k, label)
_PANEL = re.compile(r"^\(?[a-h]\)?$")


def _roles(fig):
    roles = {}
    if getattr(fig, "_suptitle", None) is not None:
        roles[id(fig._suptitle)] = "suptitle"
    for ax in fig.axes:
        for t in ax.get_xticklabels(which="both") + ax.get_yticklabels(which="both"):
            roles[id(t)] = "tick"
        for t in (ax.xaxis.get_offset_text(), ax.yaxis.get_offset_text()):
            roles[id(t)] = "tick"
        for t in (ax.xaxis.label, ax.yaxis.label):
            roles[id(t)] = "label"
        for t in (ax.title, ax._left_title, ax._right_title):
            roles[id(t)] = "title"
        leg = ax.get_legend()
        if leg is not None:
            for t in leg.get_texts() + [leg.get_title()]:
                roles[id(t)] = "legend"
    for leg in fig.legends:
        for t in leg.get_texts() + [leg.get_title()]:
            roles[id(t)] = "legend"
    return roles


def apply_print_sizes(fig, name):
    """Resize all text so it prints at PT sizes once the figure is scaled into the paper."""
    target_w = TEXT_WIDTH_IN * PRINT_FRACTION.get(name, 1.0)
    # notebooks override fonts (Times New Roman, STIX math) after import, so re-apply ours here
    mpl.rcParams.update({k: v for k, v in RC.items() if k.startswith(("font.", "mathtext."))})
    for t in fig.findobj(Text):
        t.set_fontfamily(FONT)
        t.set_math_fontfamily("cm")      # math font is fixed per text at creation; reset it
    for _ in range(2):  # text size changes the tight bbox, so iterate once
        fig.canvas.draw()
        bbox = fig.get_tightbbox(fig.canvas.get_renderer())
        scale = target_w / bbox.width  # printed inches per figure inch
        roles = _roles(fig)
        for t in fig.findobj(Text):
            s = t.get_text().strip()
            if not s:
                continue
            role = roles.get(id(t))
            if role == "label":
                new = describe(t.get_text())
                if new != t.get_text():
                    t.set_text(new)
            if role is None:
                role = "panel" if _PANEL.match(s) else "annot"
            t.set_fontsize(PT[role] / scale)
            if role == "panel":
                t.set_fontweight("normal")   # panel letters (a), (b), ... in regular weight


def wrap_long_labels(fig):
    """Break an axis label at its comma when it is longer than the axis it labels."""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    for ax in fig.axes:
        box = ax.get_window_extent(r)
        for lab, length in ((ax.xaxis.label, box.width), (ax.yaxis.label, box.height)):
            txt = lab.get_text()
            if ", " in txt and "\n" not in txt:
                ext = lab.get_window_extent(r)
                if max(ext.width, ext.height) > 0.95 * length:
                    lab.set_text(txt.replace(", ", ",\n", 1))
    _separate_panels(fig)


def _separate_panels(fig, max_iter=8):
    """Widen the gap between side-by-side panels until no y-label runs into the panel on its left."""
    def clash():
        fig.canvas.draw()
        r = fig.canvas.get_renderer()
        axes = [a for a in fig.axes if a.get_visible()]
        for ax in axes:
            lab = ax.yaxis.label
            if not lab.get_text():
                continue
            le = lab.get_window_extent(r)
            for other in axes:
                if other is ax:
                    continue
                ob = other.get_tightbbox(r)
                if ob is not None and le.overlaps(ob) and ob.x0 < le.x0:
                    return True
        return False

    for _ in range(max_iter):
        if not clash() or fig.get_layout_engine() is not None:
            return
        fig.subplots_adjust(wspace=fig.subplotpars.wspace + 0.12)


# histograms as probability distributions: each call is normalized to sum to 1, so two classes plotted
# separately (e.g. economically viable vs not) show the conditional distributions P(v | class)
import numpy as _np
from matplotlib.axes import Axes as _Axes
_orig_hist = _Axes.hist


def _prob_hist(self, x, *args, **kwargs):
    if kwargs.get("weights") is None and not kwargs.get("density", False):
        arr = _np.asarray(x, dtype=float) if not isinstance(x, (list, tuple)) or _np.ndim(x) == 1 else None
        if arr is not None and arr.ndim == 1 and arr.size:
            kwargs["weights"] = _np.full(arr.size, 1.0 / arr.size)
    return _orig_hist(self, x, *args, **kwargs)


_Axes.hist = _prob_hist

_orig_savefig = Figure.savefig


def _savefig(self, fname, *args, **kwargs):
    if isinstance(fname, (str, os.PathLike)):
        name = os.path.splitext(os.path.basename(str(fname)))[0]
        try:
            apply_print_sizes(self, name)
            wrap_long_labels(self)
        except Exception as exc:  # never block saving because of styling
            print(f"uwstyle: could not resize text in {name}: {exc}")
    return _orig_savefig(self, fname, *args, **kwargs)


Figure.savefig = _savefig
