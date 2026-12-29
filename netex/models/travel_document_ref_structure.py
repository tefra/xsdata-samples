from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_travel_document_ref_structure_type import (
    NameOfClassTravelDocumentRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TravelDocumentRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a TRAVEL DOCUMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TravelDocumentRefStructure
    """

    name_of_ref_class: NameOfClassTravelDocumentRefStructureType = field(
        default=NameOfClassTravelDocumentRefStructureType.TRAVEL_DOCUMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
