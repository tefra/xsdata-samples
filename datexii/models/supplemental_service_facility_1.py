from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.service_facility_type_enum_3 import (
    ServiceFacilityTypeEnum3,
)
from datexii.models.supplemental_facility_1 import SupplementalFacility1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class SupplementalServiceFacility1(SupplementalFacility1):
    class Meta:
        name = "SupplementalServiceFacility"

    service_facility_type: ServiceFacilityTypeEnum3 = field(
        metadata={
            "name": "serviceFacilityType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        }
    )
    number_of_subitems: int | None = field(
        default=None,
        metadata={
            "name": "numberOfSubitems",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    distance_from_origin_facility: int | None = field(
        default=None,
        metadata={
            "name": "distanceFromOriginFacility",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    supplemental_service_facility_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_supplementalServiceFacilityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
