from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.equipment_or_system_fault_type_enum_2 import (
    EquipmentOrSystemFaultTypeEnum2,
)
from datexii.models.equipment_or_system_type_enum_2 import (
    EquipmentOrSystemTypeEnum2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.traffic_element import TrafficElement

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class EquipmentOrSystemFault(TrafficElement):
    equipment_or_system_fault_type: EquipmentOrSystemFaultTypeEnum2 = field(
        metadata={
            "name": "equipmentOrSystemFaultType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    faulty_equipment_or_system_type: EquipmentOrSystemTypeEnum2 = field(
        metadata={
            "name": "faultyEquipmentOrSystemType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    equipment_or_system_fault_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_equipmentOrSystemFaultExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
