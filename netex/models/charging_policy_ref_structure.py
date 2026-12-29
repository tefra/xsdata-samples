from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_charging_policy_ref_structure_type import (
    NameOfClassChargingPolicyRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ChargingPolicyRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a CHARGING POLICY usage parameter.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ChargingPolicyRefStructure
    """

    name_of_ref_class: NameOfClassChargingPolicyRefStructureType = field(
        default=NameOfClassChargingPolicyRefStructureType.CHARGING_POLICY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
