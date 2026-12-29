from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_layout_mode import StLayoutMode

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtLayoutMode:
    class Meta:
        name = "CT_LayoutMode"

    val: StLayoutMode = field(
        default=StLayoutMode.FACTOR,
        metadata={
            "type": "Attribute",
        },
    )
