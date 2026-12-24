from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.parking_route import ParkingRoute
from datexii.models.parking_route_details_versioned_reference import (
    ParkingRouteDetailsVersionedReference,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingRouteByReference(ParkingRoute):
    parking_route_reference: ParkingRouteDetailsVersionedReference = field(
        metadata={
            "name": "parkingRouteReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    parking_route_by_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_parkingRouteByReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
