from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMeasureDimensionMap:
    class Meta:
        name = "CT_MeasureDimensionMap"

    measure_group: int | None = field(
        default=None,
        metadata={
            "name": "measureGroup",
            "type": "Attribute",
        },
    )
    dimension: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
