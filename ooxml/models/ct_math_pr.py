from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_break_bin import CtBreakBin
from ooxml.models.ct_break_bin_sub import CtBreakBinSub
from ooxml.models.ct_lim_loc import CtLimLoc
from ooxml.models.ct_omath_jc import CtOmathJc
from ooxml.models.ct_on_off_1 import CtOnOff1
from ooxml.models.ct_string_1 import CtString1
from ooxml.models.ct_twips_measure_1 import CtTwipsMeasure1

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtMathPr:
    class Meta:
        name = "CT_MathPr"

    math_font: CtString1 | None = field(
        default=None,
        metadata={
            "name": "mathFont",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    brk_bin: CtBreakBin | None = field(
        default=None,
        metadata={
            "name": "brkBin",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    brk_bin_sub: CtBreakBinSub | None = field(
        default=None,
        metadata={
            "name": "brkBinSub",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    small_frac: CtOnOff1 | None = field(
        default=None,
        metadata={
            "name": "smallFrac",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    disp_def: CtOnOff1 | None = field(
        default=None,
        metadata={
            "name": "dispDef",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    l_margin: CtTwipsMeasure1 | None = field(
        default=None,
        metadata={
            "name": "lMargin",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    r_margin: CtTwipsMeasure1 | None = field(
        default=None,
        metadata={
            "name": "rMargin",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    def_jc: CtOmathJc | None = field(
        default=None,
        metadata={
            "name": "defJc",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    pre_sp: CtTwipsMeasure1 | None = field(
        default=None,
        metadata={
            "name": "preSp",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    post_sp: CtTwipsMeasure1 | None = field(
        default=None,
        metadata={
            "name": "postSp",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    inter_sp: CtTwipsMeasure1 | None = field(
        default=None,
        metadata={
            "name": "interSp",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    intra_sp: CtTwipsMeasure1 | None = field(
        default=None,
        metadata={
            "name": "intraSp",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    wrap_indent_or_wrap_right: CtTwipsMeasure1 | CtOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "wrapIndent",
                    "type": CtTwipsMeasure1,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "wrapRight",
                    "type": CtOnOff1,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
            ),
        },
    )
    int_lim: CtLimLoc | None = field(
        default=None,
        metadata={
            "name": "intLim",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    nary_lim: CtLimLoc | None = field(
        default=None,
        metadata={
            "name": "naryLim",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
