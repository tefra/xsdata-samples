from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_time_unit import StTimeUnit

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtTimeUnit:
    class Meta:
        name = "CT_TimeUnit"

    val: StTimeUnit = field(
        default=StTimeUnit.DAYS,
        metadata={
            "type": "Attribute",
        },
    )
