from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.dedicated_parking_spaces import DedicatedParkingSpaces
from datexii.models.extension_type import ExtensionType
from datexii.models.facility_object_2 import FacilityObject2
from datexii.models.supplemental_facility_2 import SupplementalFacility2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class Facility2(FacilityObject2):
    class Meta:
        name = "Facility"

    supplemental_facility: list[SupplementalFacility2] = field(
        default_factory=list,
        metadata={
            "name": "supplementalFacility",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    dedicated_parking_spaces: list[DedicatedParkingSpaces] = field(
        default_factory=list,
        metadata={
            "name": "dedicatedParkingSpaces",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    facility_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_facilityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
