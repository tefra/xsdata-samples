from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ctrl_pr import CtCtrlPr
from ooxml.models.ct_on_off_1 import CtOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtBorderBoxPr:
    class Meta:
        name = "CT_BorderBoxPr"

    hide_top: CtOnOff1 | None = field(
        default=None,
        metadata={
            "name": "hideTop",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    hide_bot: CtOnOff1 | None = field(
        default=None,
        metadata={
            "name": "hideBot",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    hide_left: CtOnOff1 | None = field(
        default=None,
        metadata={
            "name": "hideLeft",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    hide_right: CtOnOff1 | None = field(
        default=None,
        metadata={
            "name": "hideRight",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    strike_h: CtOnOff1 | None = field(
        default=None,
        metadata={
            "name": "strikeH",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    strike_v: CtOnOff1 | None = field(
        default=None,
        metadata={
            "name": "strikeV",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    strike_bltr: CtOnOff1 | None = field(
        default=None,
        metadata={
            "name": "strikeBLTR",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    strike_tlbr: CtOnOff1 | None = field(
        default=None,
        metadata={
            "name": "strikeTLBR",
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
