from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.location_structure import LocationStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CircularAreaStructure(LocationStructure):
    """
    Type for a circular area centered around a point that may be expressed
    in concrete WGS 84 Coordinates or any gml compatible point coordinates
    format. (since SIRI 2.1).

    :ivar radius: Radius around the center point in meters.
    """

    radius: int | None = field(
        default=None,
        metadata={
            "name": "Radius",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
