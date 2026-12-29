from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ctrl_pr import CtCtrlPr
from ooxml.models.ct_ftype import CtFtype

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtFpr:
    class Meta:
        name = "CT_FPr"

    type_value: CtFtype | None = field(
        default=None,
        metadata={
            "name": "type",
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
