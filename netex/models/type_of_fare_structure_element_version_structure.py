from __future__ import annotations

from dataclasses import dataclass

from .type_of_entity_version_structure import TypeOfEntityVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFareStructureElementVersionStructure(TypeOfEntityVersionStructure):
    """
    Type for TYPE OF FARE STRUCTURE ELEMENT.
    """

    class Meta:
        name = "TypeOfFareStructureElement_VersionStructure"
