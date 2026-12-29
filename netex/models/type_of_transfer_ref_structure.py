from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_transfer_ref_structure_type import (
    NameOfClassTypeOfTransferRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfTransferRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF TRANSFER.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfTransferRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfTransferRefStructureType = field(
        default=NameOfClassTypeOfTransferRefStructureType.TYPE_OF_TRANSFER,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
