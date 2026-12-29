from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ctrl_pr import CtCtrlPr
from ooxml.models.ct_on_off_1 import CtOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtSsubSupPr:
    class Meta:
        name = "CT_SSubSupPr"

    aln_scr: CtOnOff1 | None = field(
        default=None,
        metadata={
            "name": "alnScr",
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
