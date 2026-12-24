from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.general_instruction_to_road_users_type_enum_2 import (
    GeneralInstructionToRoadUsersTypeEnum2,
)
from datexii.models.multilingual_string import MultilingualString
from datexii.models.network_management_definition import (
    NetworkManagementDefinition,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class GeneralInstructionOrMessageToRoadUsersDefinition(
    NetworkManagementDefinition
):
    general_instruction_to_road_users_type: (
        GeneralInstructionToRoadUsersTypeEnum2 | None
    ) = field(
        default=None,
        metadata={
            "name": "generalInstructionToRoadUsersType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    general_message_to_road_users: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "generalMessageToRoadUsers",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    general_instruction_or_message_to_road_users_definition_extension: (
        ExtensionType | None
    ) = field(
        default=None,
        metadata={
            "name": "_generalInstructionOrMessageToRoadUsersDefinitionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
