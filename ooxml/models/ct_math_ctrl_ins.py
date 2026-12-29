from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_rpr_2 import CtRpr2
from ooxml.models.ct_rpr_change import CtRprChange
from ooxml.models.ct_track_change import CtTrackChange

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtMathCtrlIns(CtTrackChange):
    class Meta:
        name = "CT_MathCtrlIns"

    del_or_r_pr: CtRprChange | CtRpr2 | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "del",
                    "type": CtRprChange,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "rPr",
                    "type": CtRpr2,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )
