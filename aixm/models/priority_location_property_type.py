from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.location_property_type import LocationPropertyType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class PriorityLocationPropertyType(LocationPropertyType):
    priority: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
