from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_validity_trigger_ref_structure_type import (
    NameOfClassValidityTriggerRefStructureType,
)
from .validity_condition_ref_structure import ValidityConditionRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ValidityTriggerRefStructure(ValidityConditionRefStructure):
    """
    Type for a reference to a VALIDITY TRIGGER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ValidityTriggerRefStructure
    """

    name_of_ref_class: NameOfClassValidityTriggerRefStructureType = field(
        default=NameOfClassValidityTriggerRefStructureType.VALIDITY_TRIGGER,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
