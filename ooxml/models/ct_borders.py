from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_border_2 import CtBorder2

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtBorders:
    class Meta:
        name = "CT_Borders"

    border: list[CtBorder2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
