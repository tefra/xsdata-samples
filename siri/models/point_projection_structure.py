from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from siri.models.abstract_projection import AbstractProjection
from siri.models.coordinates_structure import CoordinatesStructure

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class PointProjectionStructure(AbstractProjection):
    """
    Type for geospatial Position of a point.

    May be expressed in concrete WGS 84 Coordinates or any GML compatible
    point coordinates format.

    :ivar longitude: Longitude from Greenwich Meridian. -180° (East) to
        +180° (West).
    :ivar latitude: Latitude from equator. -90° (South) to +90° (North).
    :ivar altitude: Altitude.
    :ivar coordinates: Coordinates of points in a GML compatible format,
        as indicated by srsName attribute.
    :ivar precision: Precision for point measurement. In meters.
    :ivar id: Identifier of POINT.
    :ivar srs_name: identifier of data reference system for geocodes, if
        point is specified as GML compatible Coordinates. A GML value.
        If not specified taken from system configuration.
    """

    longitude: Decimal | None = field(
        default=None,
        metadata={
            "name": "Longitude",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
            "min_inclusive": Decimal(-180),
            "max_inclusive": Decimal(180),
        },
    )
    latitude: Decimal | None = field(
        default=None,
        metadata={
            "name": "Latitude",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
            "min_inclusive": Decimal(-90),
            "max_inclusive": Decimal(90),
        },
    )
    altitude: Decimal | None = field(
        default=None,
        metadata={
            "name": "Altitude",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
            "min_inclusive": Decimal(-1000),
            "max_inclusive": Decimal(5000),
        },
    )
    coordinates: CoordinatesStructure | None = field(
        default=None,
        metadata={
            "name": "Coordinates",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
    precision: int | None = field(
        default=None,
        metadata={
            "name": "Precision",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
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
