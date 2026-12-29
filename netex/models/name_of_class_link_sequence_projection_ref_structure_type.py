from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassLinkSequenceProjectionRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    LinkSequenceProjection.
    """

    LINK_SEQUENCE_PROJECTION = "LinkSequenceProjection"
