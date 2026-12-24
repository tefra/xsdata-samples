from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.availability_enum_4 import AvailabilityEnum4
from datexii.models.extension_type import ExtensionType
from datexii.models.facility_object_2 import FacilityObject2
from datexii.models.user_type_enum_4 import UserTypeEnum4

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class SupplementalFacility2(FacilityObject2):
    class Meta:
        name = "SupplementalFacility"

    availability: AvailabilityEnum4 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    quantity: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    regularly_cleaned: bool | None = field(
        default=None,
        metadata={
            "name": "regularlyCleaned",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    applicable_for_user: list[UserTypeEnum4] = field(
        default_factory=list,
        metadata={
            "name": "applicableForUser",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    nearby: bool | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    supplemental_facility_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_supplementalFacilityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
