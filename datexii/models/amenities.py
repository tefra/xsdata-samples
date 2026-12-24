from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class Amenities:
    illuminated: bool | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    roofed: bool | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    illuminated_recharging_parking_nearby: bool | None = field(
        default=None,
        metadata={
            "name": "illuminatedRechargingParkingNearby",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    roofed_recharging_parking_nearby: bool | None = field(
        default=None,
        metadata={
            "name": "roofedRechargingParkingNearby",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    amenities_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_amenitiesExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
