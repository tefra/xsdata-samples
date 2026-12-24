from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.equipment_type_enum_4 import EquipmentTypeEnum4
from datexii.models.extension_type import ExtensionType
from datexii.models.supplemental_facility_2 import SupplementalFacility2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class SupplementalEquipment2(SupplementalFacility2):
    class Meta:
        name = "SupplementalEquipment"

    equipment_type: EquipmentTypeEnum4 = field(
        metadata={
            "name": "equipmentType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    supplemental_equipment_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_supplementalEquipmentExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
