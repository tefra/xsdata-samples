from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_1 import Condition1
from datexii.models.condition_type_enum_2 import ConditionTypeEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class NonCodableCondition(Condition1):
    condition: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    type_value: ConditionTypeEnum2 = field(
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        }
    )
    non_codable_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_nonCodableConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
