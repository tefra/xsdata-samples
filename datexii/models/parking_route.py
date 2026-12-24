from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.rgb_colour import RgbColour

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingRoute:
    parking_route_colour: RgbColour | None = field(
        default=None,
        metadata={
            "name": "parkingRouteColour",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    parking_route_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_parkingRouteExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
