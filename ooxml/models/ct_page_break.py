from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_break import CtBreak

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPageBreak:
    class Meta:
        name = "CT_PageBreak"

    brk: list[CtBreak] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    count: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    manual_break_count: int = field(
        default=0,
        metadata={
            "name": "manualBreakCount",
            "type": "Attribute",
        },
    )
