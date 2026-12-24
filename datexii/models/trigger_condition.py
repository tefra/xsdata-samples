from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_3 import Condition3
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class TriggerCondition(Condition3):
    trigger_definition: str = field(
        metadata={
            "name": "triggerDefinition",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "max_length": 1024,
        }
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    trigger_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_triggerConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
