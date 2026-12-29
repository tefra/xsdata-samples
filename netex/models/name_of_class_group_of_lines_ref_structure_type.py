from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassGroupOfLinesRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    GroupOfLines.
    """

    GROUP_OF_LINES = "GroupOfLines"
    NETWORK = "Network"
