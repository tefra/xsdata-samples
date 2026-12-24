from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.network_management_definition import (
    NetworkManagementDefinition,
)
from datexii.models.winter_equipment_management_type_enum_2 import (
    WinterEquipmentManagementTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class WinterDrivingManagementDefinition(NetworkManagementDefinition):
    winter_equipment_management_type: WinterEquipmentManagementTypeEnum2 = (
        field(
            metadata={
                "name": "winterEquipmentManagementType",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            }
        )
    )
    winter_driving_management_definition_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_winterDrivingManagementDefinitionExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            },
        )
    )
