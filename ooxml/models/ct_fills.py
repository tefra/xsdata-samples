from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_fill_1 import CtFill1

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFills:
    class Meta:
        name = "CT_Fills"

    fill: list[CtFill1] = field(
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
