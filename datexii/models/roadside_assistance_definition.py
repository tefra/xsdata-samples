from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.operator_action_definition import OperatorActionDefinition
from datexii.models.roadside_assistance_type_enum_2 import (
    RoadsideAssistanceTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class RoadsideAssistanceDefinition(OperatorActionDefinition):
    roadside_assistance_type: RoadsideAssistanceTypeEnum2 = field(
        metadata={
            "name": "roadsideAssistanceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    roadside_assistance_definition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_roadsideAssistanceDefinitionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
