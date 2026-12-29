from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .pos import Pos

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LocationStructure2:
    """
    Type for geospatial Position of a point.

    May be expressed in concrete WGS 84 Coordinates or any gml compatible
    point coordinates format.

    Attributes:
        longitude: Longitude from Greenwich Meridian. -180 (East) to
            +180 (West). Decimal degrees. e.g. 2.356
        latitude: Latitude from equator. -90 (South) to +90 (North).
            Decimal degrees. e.g. 56.356
        altitude: Altitude (metres) Above sea level.
        pos:
        precision: Precision for point measurement. In meters.
        id: Identifier of point.
        srs_name: identifier of data Reference system for geocodes if
            point is specified as gml compatible Coordinates. A gml
            value. If not specified taken from system configuration.
    """

    class Meta:
        name = "LocationStructure"

    longitude: Decimal | None = field(
        default=None,
        metadata={
            "name": "Longitude",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_inclusive": Decimal(-180),
            "max_inclusive": Decimal(180),
        },
    )
    latitude: Decimal | None = field(
        default=None,
        metadata={
            "name": "Latitude",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_inclusive": Decimal(-90),
            "max_inclusive": Decimal(90),
        },
    )
    altitude: Decimal | None = field(
        default=None,
        metadata={
            "name": "Altitude",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_inclusive": Decimal(-1000),
            "max_inclusive": Decimal(5000),
        },
    )
    pos: Pos | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    precision: Decimal | None = field(
        default=None,
        metadata={
            "name": "Precision",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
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
