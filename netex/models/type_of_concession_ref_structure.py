from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_concession_ref_structure_type import (
    NameOfClassTypeOfConcessionRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfConcessionRefStructure(TypeOfValueRefStructure):
    """
    Type for Reference to a TYPE OF CONCESSION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfConcessionRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfConcessionRefStructureType = field(
        default=NameOfClassTypeOfConcessionRefStructureType.TYPE_OF_CONCESSION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
