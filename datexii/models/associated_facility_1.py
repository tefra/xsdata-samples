from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_object_versioned_reference_1 import (
    FacilityObjectVersionedReference1,
)
from datexii.models.facility_type_enum_4 import FacilityTypeEnum4
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class AssociatedFacility1:
    class Meta:
        name = "AssociatedFacility"

    type_value: FacilityTypeEnum4 = field(
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        }
    )
    facility_reference: FacilityObjectVersionedReference1 | None = field(
        default=None,
        metadata={
            "name": "facilityReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    associated_facility_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_associatedFacilityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
