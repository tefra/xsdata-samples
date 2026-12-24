from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.availability_enum_3 import AvailabilityEnum3
from datexii.models.extension_type import ExtensionType
from datexii.models.facility_object_1 import FacilityObject1
from datexii.models.user_type_enum_3 import UserTypeEnum3

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class SupplementalFacility1(FacilityObject1):
    class Meta:
        name = "SupplementalFacility"

    availability: AvailabilityEnum3 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    quantity: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    regularly_cleaned: bool | None = field(
        default=None,
        metadata={
            "name": "regularlyCleaned",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    applicable_for_user: list[UserTypeEnum3] = field(
        default_factory=list,
        metadata={
            "name": "applicableForUser",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    supplemental_facility_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_supplementalFacilityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
