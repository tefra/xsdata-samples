from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.network_management_definition import (
    NetworkManagementDefinition,
)
from datexii.models.speed_management_type_enum_2 import (
    SpeedManagementTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class SpeedManagementDefinition(NetworkManagementDefinition):
    speed_management_type: SpeedManagementTypeEnum2 = field(
        metadata={
            "name": "speedManagementType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    temporary_speed_limit: float | None = field(
        default=None,
        metadata={
            "name": "temporarySpeedLimit",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    speed_management_definition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_speedManagementDefinitionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
