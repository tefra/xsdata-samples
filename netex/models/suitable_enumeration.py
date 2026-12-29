from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SuitableEnumeration(StrEnum):
    """
    Allowed values for a SUITABILITY.
    """

    SUITABLE = "suitable"
    NOT_SUITABLE = "notSuitable"
