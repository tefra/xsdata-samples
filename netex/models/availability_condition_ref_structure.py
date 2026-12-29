from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_availability_condition_ref_structure_type import (
    NameOfClassAvailabilityConditionRefStructureType,
)
from .validity_condition_ref_structure import ValidityConditionRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AvailabilityConditionRefStructure(ValidityConditionRefStructure):
    """
    Type for a reference to an AVAILABILITY CONDITION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            AvailabilityConditionRefStructure
    """

    name_of_ref_class: NameOfClassAvailabilityConditionRefStructureType = field(
        default=NameOfClassAvailabilityConditionRefStructureType.AVAILABILITY_CONDITION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
