from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTypeOfLinkSequenceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TypeOfLinkSequence.
    """

    TYPE_OF_ENTITY = "TypeOfEntity"
    TYPE_OF_LINK_SEQUENCE = "TypeOfLinkSequence"
