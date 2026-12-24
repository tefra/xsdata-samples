from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassResellingRefStructureType(StrEnum):
    EXCHANGING = "Exchanging"
    REFUNDING = "Refunding"
    REPLACING = "Replacing"
    RESELLING = "Reselling"
