from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.network_management_definition import (
    NetworkManagementDefinition,
)
from datexii.models.vms_controller_status import VmsControllerStatus

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class SignSettingDefinition(NetworkManagementDefinition):
    setting: list[VmsControllerStatus] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    sign_setting_definition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_signSettingDefinitionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
