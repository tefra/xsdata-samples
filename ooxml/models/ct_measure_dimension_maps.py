from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_measure_dimension_map import CtMeasureDimensionMap

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMeasureDimensionMaps:
    class Meta:
        name = "CT_MeasureDimensionMaps"

    map: list[CtMeasureDimensionMap] = field(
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
