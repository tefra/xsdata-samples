from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_bar_grouping import StBarGrouping

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtBarGrouping:
    class Meta:
        name = "CT_BarGrouping"

    val: StBarGrouping = field(
        default=StBarGrouping.CLUSTERED,
        metadata={
            "type": "Attribute",
        },
    )
