from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_rpr_2 import CtRpr2
from ooxml.models.ct_track_change import CtTrackChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtMathCtrlDel(CtTrackChange):
    class Meta:
        name = "CT_MathCtrlDel"

    r_pr: CtRpr2 | None = field(
        default=None,
        metadata={
            "name": "rPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
