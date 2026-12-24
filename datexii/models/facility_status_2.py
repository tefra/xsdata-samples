from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_object_status_2 import FacilityObjectStatus2
from datexii.models.supplemental_facility_status_2 import (
    SupplementalFacilityStatus2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class FacilityStatus2(FacilityObjectStatus2):
    class Meta:
        name = "FacilityStatus"

    supplemental_facility_status: list[SupplementalFacilityStatus2] = field(
        default_factory=list,
        metadata={
            "name": "supplementalFacilityStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    facility_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_facilityStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
