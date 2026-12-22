from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extension_type import ExtensionType
from siri.models.network_management import NetworkManagement
from siri.models.winter_equipment_management_type_enum import (
    WinterEquipmentManagementTypeEnum,
)

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class WinterDrivingManagement(NetworkManagement):
    winter_equipment_management_type: WinterEquipmentManagementTypeEnum = (
        field(
            metadata={
                "name": "winterEquipmentManagementType",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            }
        )
    )
    winter_driving_management_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "winterDrivingManagementExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
