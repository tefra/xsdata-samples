from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_object_status_2 import FacilityObjectStatus2
from datexii.models.operation_status_enum_4 import OperationStatusEnum4

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class SupplementalFacilityStatus2(FacilityObjectStatus2):
    class Meta:
        name = "SupplementalFacilityStatus"

    quantity_override: int | None = field(
        default=None,
        metadata={
            "name": "quantityOverride",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    number_of_subitems_override: int | None = field(
        default=None,
        metadata={
            "name": "numberOfSubitemsOverride",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    vacant_subitems: int | None = field(
        default=None,
        metadata={
            "name": "vacantSubitems",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    equipment_operation_status: OperationStatusEnum4 | None = field(
        default=None,
        metadata={
            "name": "equipmentOperationStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    supplemental_facility_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_supplementalFacilityStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
