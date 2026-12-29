from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtSphereCoords:
    class Meta:
        name = "CT_SphereCoords"

    lat: int = field(
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_exclusive": 21600000,
        }
    )
    lon: int = field(
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_exclusive": 21600000,
        }
    )
    rev: int = field(
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_exclusive": 21600000,
        }
    )
