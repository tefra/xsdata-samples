from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_object_versioned_reference_3 import (
    FacilityObjectVersionedReference3,
)
from datexii.models.identified_area import IdentifiedArea

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class SupplementalFacility3(IdentifiedArea):
    class Meta:
        name = "SupplementalFacility"

    reference: FacilityObjectVersionedReference3 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    supplemental_facility_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_supplementalFacilityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
