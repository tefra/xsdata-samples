from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_validity_condition_ref_structure_type import (
    NameOfClassValidityConditionRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ValidityConditionRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a VALIDITY CONDITION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ValidityConditionRefStructure
    """

    name_of_ref_class: NameOfClassValidityConditionRefStructureType = field(
        default=NameOfClassValidityConditionRefStructureType.VALIDITY_CONDITION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
