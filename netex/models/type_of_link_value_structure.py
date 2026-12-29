from __future__ import annotations

from dataclasses import dataclass

from .type_of_entity_version_structure import TypeOfEntityVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfLinkValueStructure(TypeOfEntityVersionStructure):
    """
    Type for a TYPE OF LINK.
    """

    class Meta:
        name = "TypeOfLink_ValueStructure"
