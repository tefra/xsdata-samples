from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_object_versioned_reference_2 import (
    FacilityObjectVersionedReference2,
)
from datexii.models.facility_type_enum_5 import FacilityTypeEnum5
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class AssociatedFacility2:
    class Meta:
        name = "AssociatedFacility"

    type_value: FacilityTypeEnum5 = field(
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    facility_reference: FacilityObjectVersionedReference2 | None = field(
        default=None,
        metadata={
            "name": "facilityReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    associated_facility_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_associatedFacilityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
