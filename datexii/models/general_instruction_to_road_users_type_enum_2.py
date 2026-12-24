from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.general_instruction_to_road_users_type_enum_1 import (
    GeneralInstructionToRoadUsersTypeEnum1,
)
from datexii.models.general_instruction_to_road_users_type_enum_extension_type import (
    GeneralInstructionToRoadUsersTypeEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class GeneralInstructionToRoadUsersTypeEnum2:
    class Meta:
        name = "_GeneralInstructionToRoadUsersTypeEnum"

    value: GeneralInstructionToRoadUsersTypeEnum1 = field()
    extended_value: (
        GeneralInstructionToRoadUsersTypeEnumExtensionType | None
    ) = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
