from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.priority_rule_type_enum_2 import PriorityRuleTypeEnum2
from datexii.models.type_of_regulation import TypeOfRegulation
from datexii.models.vehicle_characteristics import VehicleCharacteristics

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class PriorityRule(TypeOfRegulation):
    priority_rule_type: list[PriorityRuleTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "priorityRuleType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "min_occurs": 1,
        },
    )
    respect_bicycle: bool | None = field(
        default=None,
        metadata={
            "name": "respectBicycle",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    give_way_to: list[VehicleCharacteristics] = field(
        default_factory=list,
        metadata={
            "name": "giveWayTo",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    priority_rule_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_priorityRuleExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
