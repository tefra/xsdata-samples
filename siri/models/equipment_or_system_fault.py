from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.equipment_or_system_fault_type_enum import (
    EquipmentOrSystemFaultTypeEnum,
)
from siri.models.equipment_or_system_type_enum import EquipmentOrSystemTypeEnum
from siri.models.extension_type import ExtensionType
from siri.models.traffic_element import TrafficElement

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class EquipmentOrSystemFault(TrafficElement):
    equipment_or_system_fault_type: EquipmentOrSystemFaultTypeEnum = field(
        metadata={
            "name": "equipmentOrSystemFaultType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    faulty_equipment_or_system_type: EquipmentOrSystemTypeEnum = field(
        metadata={
            "name": "faultyEquipmentOrSystemType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    equipment_or_system_fault_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "equipmentOrSystemFaultExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
