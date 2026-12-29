from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_travel_document_ref_structure_type import (
    NameOfClassTypeOfTravelDocumentRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfTravelDocumentRefStructure(TypeOfValueRefStructure):
    """
    Type for Reference to a TYPE OF TRAVEL DOCUMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfTravelDocumentRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfTravelDocumentRefStructureType = field(
        default=NameOfClassTypeOfTravelDocumentRefStructureType.TYPE_OF_TRAVEL_DOCUMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
