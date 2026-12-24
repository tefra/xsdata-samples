from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.degrees_type_direction import DegreesTypeDirection

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DegreesType:
    value: int = field(
        metadata={
            "max_inclusive": 359,
        }
    )
    direction: DegreesTypeDirection | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
