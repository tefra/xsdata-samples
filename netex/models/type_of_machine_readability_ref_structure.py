from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_machine_readability_ref_structure_type import (
    NameOfClassTypeOfMachineReadabilityRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfMachineReadabilityRefStructure(TypeOfValueRefStructure):
    """
    Type for Reference to a TYPE OF MACHINE READABILITY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfMachineReadabilityRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfMachineReadabilityRefStructureType = field(
        default=NameOfClassTypeOfMachineReadabilityRefStructureType.TYPE_OF_MACHINE_READABILITY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
