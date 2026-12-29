from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_recharging_plan_ref_structure_type import (
    NameOfClassRechargingPlanRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingPlanRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a RECHARGING PLAN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RechargingPlanRefStructure
    """

    name_of_ref_class: NameOfClassRechargingPlanRefStructureType = field(
        default=NameOfClassRechargingPlanRefStructureType.RECHARGING_PLAN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
