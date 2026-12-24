from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_object_1 import FacilityObject1
from datexii.models.supplemental_facility_1 import SupplementalFacility1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class Facility1(FacilityObject1):
    class Meta:
        name = "Facility"

    supplemental_facility: list[SupplementalFacility1] = field(
        default_factory=list,
        metadata={
            "name": "supplementalFacility",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    facility_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_facilityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
