from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from decimal import Decimal
from typing import ForwardRef

from .coordinates_structure import CoordinatesStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class LocationStructure1:
    """
    Type for gepspatial Position of a point.

    May be expressed in concrete WGS 84 Coordinates or any gml compatible
    point coordinates format.

    Attributes:
        longitude_or_latitude_or_coordinates:
        precision: Precision for point measurement. In meters.
        id: Identifier of POINT.
        srs_name: identifier of data reference system for geocodes if
            point is specified as gml compatible Coordinates. A gml
            value. If not specified taken from system configuration.
    """

    class Meta:
        name = "LocationStructure"

    longitude_or_latitude_or_coordinates: Sequence[
        LocationStructure1.Longitude
        | LocationStructure1.Latitude
        | CoordinatesStructure
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "Longitude",
                    "type": ForwardRef("LocationStructure1.Longitude"),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "Latitude",
                    "type": ForwardRef("LocationStructure1.Latitude"),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "Coordinates",
                    "type": CoordinatesStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
            "max_occurs": 2,
        },
    )
    precision: int | None = field(
        default=None,
        metadata={
            "name": "Precision",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    srs_name: str | None = field(
        default=None,
        metadata={
            "name": "srsName",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class Longitude:
        value: Decimal = field(
            metadata={
                "min_inclusive": Decimal(-180),
                "max_inclusive": Decimal(180),
            }
        )

    @dataclass(kw_only=True)
    class Latitude:
        value: Decimal = field(
            metadata={
                "min_inclusive": Decimal(-90),
                "max_inclusive": Decimal(90),
            }
        )
