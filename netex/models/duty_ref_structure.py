from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_duty_ref_structure_type import (
    NameOfClassDutyRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DutyRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a DUTY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DutyRefStructure
    """

    name_of_ref_class: NameOfClassDutyRefStructureType = field(
        default=NameOfClassDutyRefStructureType.DUTY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
