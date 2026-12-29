from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_char import CtChar
from ooxml.models.ct_ctrl_pr import CtCtrlPr

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtAccPr:
    class Meta:
        name = "CT_AccPr"

    chr: CtChar | None = field(
        default=None,
        metadata={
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
