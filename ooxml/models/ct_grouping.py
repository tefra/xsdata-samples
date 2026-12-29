from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_grouping import StGrouping

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtGrouping:
    class Meta:
        name = "CT_Grouping"

    val: StGrouping = field(
        default=StGrouping.STANDARD,
        metadata={
            "type": "Attribute",
        },
    )
