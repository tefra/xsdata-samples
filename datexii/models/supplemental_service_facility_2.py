from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.service_facility_type_enum_4 import (
    ServiceFacilityTypeEnum4,
)
from datexii.models.supplemental_facility_2 import SupplementalFacility2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class SupplementalServiceFacility2(SupplementalFacility2):
    class Meta:
        name = "SupplementalServiceFacility"

    service_facility_type: ServiceFacilityTypeEnum4 = field(
        metadata={
            "name": "serviceFacilityType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    number_of_subitems: int | None = field(
        default=None,
        metadata={
            "name": "numberOfSubitems",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    distance_from_origin_facility: int | None = field(
        default=None,
        metadata={
            "name": "distanceFromOriginFacility",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    supplemental_service_facility_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_supplementalServiceFacilityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
