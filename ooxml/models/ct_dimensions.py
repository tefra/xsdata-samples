from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_pivot_dimension import CtPivotDimension

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDimensions:
    class Meta:
        name = "CT_Dimensions"

    dimension: list[CtPivotDimension] = field(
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
