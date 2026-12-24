from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_1 import Condition1
from datexii.models.extension_type import ExtensionType
from datexii.models.period import Period

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class PeriodCondition(Condition1):
    period: list[Period] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
            "min_occurs": 1,
        },
    )
    period_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_periodConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
