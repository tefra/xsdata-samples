from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_object_versioned_reference_3 import (
    FacilityObjectVersionedReference3,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class DedicatedAccess:
    dedicated_access: FacilityObjectVersionedReference3 = field(
        metadata={
            "name": "dedicatedAccess",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    distance_from_parking_space: int | None = field(
        default=None,
        metadata={
            "name": "distanceFromParkingSpace",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    dedicated_access_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_dedicatedAccessExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
