from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.network_management_definition import (
    NetworkManagementDefinition,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class TrafficSignalSettingDefinition(NetworkManagementDefinition):
    setting: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "max_length": 1024,
        }
    )
    traffic_signal_setting_definition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficSignalSettingDefinitionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
