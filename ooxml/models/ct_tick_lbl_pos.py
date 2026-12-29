from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_tick_lbl_pos import StTickLblPos

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtTickLblPos:
    class Meta:
        name = "CT_TickLblPos"

    val: StTickLblPos = field(
        default=StTickLblPos.NEXT_TO,
        metadata={
            "type": "Attribute",
        },
    )
