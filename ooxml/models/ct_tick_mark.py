from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_tick_mark import StTickMark

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtTickMark:
    class Meta:
        name = "CT_TickMark"

    val: StTickMark = field(
        default=StTickMark.CROSS,
        metadata={
            "type": "Attribute",
        },
    )
