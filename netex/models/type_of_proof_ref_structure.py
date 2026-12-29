from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_proof_ref_structure_type import (
    NameOfClassTypeOfProofRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfProofRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF PROOF.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfProofRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfProofRefStructureType = field(
        default=NameOfClassTypeOfProofRefStructureType.TYPE_OF_PROOF,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
