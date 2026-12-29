from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_char import CtChar
from ooxml.models.ct_ctrl_pr import CtCtrlPr
from ooxml.models.ct_lim_loc import CtLimLoc
from ooxml.models.ct_on_off_1 import CtOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtNaryPr:
    class Meta:
        name = "CT_NaryPr"

    chr: CtChar | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    lim_loc: CtLimLoc | None = field(
        default=None,
        metadata={
            "name": "limLoc",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    grow: CtOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    sub_hide: CtOnOff1 | None = field(
        default=None,
        metadata={
            "name": "subHide",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    sup_hide: CtOnOff1 | None = field(
        default=None,
        metadata={
            "name": "supHide",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    ctrl_pr: CtCtrlPr | None = field(
        default=None,
        metadata={
            "name": "ctrlPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
