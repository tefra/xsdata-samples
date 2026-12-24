from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_2 import Condition2
from datexii.models.extension_type import ExtensionType
from datexii.models.user_type_enum_3 import UserTypeEnum3

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class UserCondition(Condition2):
    users: list[UserTypeEnum3] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    user_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_userConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
