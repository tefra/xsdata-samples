from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_object_status_1 import FacilityObjectStatus1
from datexii.models.supplemental_facility_status_1 import (
    SupplementalFacilityStatus1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class FacilityStatus1(FacilityObjectStatus1):
    class Meta:
        name = "FacilityStatus"

    supplemental_facility_status: list[SupplementalFacilityStatus1] = field(
        default_factory=list,
        metadata={
            "name": "supplementalFacilityStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    facility_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_facilityStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
