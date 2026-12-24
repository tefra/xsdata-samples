from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.access import Access
from datexii.models.access_junction import AccessJunction
from datexii.models.access_lane_specific import AccessLaneSpecific
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class VehicularAccess(Access):
    rental_car_return: bool | None = field(
        default=None,
        metadata={
            "name": "rentalCarReturn",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    usable_for_pedestrian: bool | None = field(
        default=None,
        metadata={
            "name": "usableForPedestrian",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    access_lane_specific: list[AccessLaneSpecific] = field(
        default_factory=list,
        metadata={
            "name": "accessLaneSpecific",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    corresponding_junction: AccessJunction | None = field(
        default=None,
        metadata={
            "name": "correspondingJunction",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    vehicular_access_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vehicularAccessExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
