from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.sign_setting_definition import SignSettingDefinition

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class SignSetting:
    sign_setting_definition: SignSettingDefinition = field(
        metadata={
            "name": "signSettingDefinition",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
