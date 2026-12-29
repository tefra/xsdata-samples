from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassResellingRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    Reselling.
    """

    EXCHANGING = "Exchanging"
    REFUNDING = "Refunding"
    REPLACING = "Replacing"
    RESELLING = "Reselling"
