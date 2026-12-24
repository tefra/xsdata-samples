from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.equipment_type_enum_3 import EquipmentTypeEnum3
from datexii.models.extension_type import ExtensionType
from datexii.models.supplemental_facility_1 import SupplementalFacility1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class SupplementalEquipment1(SupplementalFacility1):
    class Meta:
        name = "SupplementalEquipment"

    equipment_type: EquipmentTypeEnum3 = field(
        metadata={
            "name": "equipmentType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        }
    )
    supplemental_equipment_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_supplementalEquipmentExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
