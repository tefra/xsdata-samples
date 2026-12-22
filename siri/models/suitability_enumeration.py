from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.ifopt.org.uk/acsb"


class SuitabilityEnumeration(StrEnum):
    """
    Identification of specific SUITABILITY.
    """

    SUITABLE = "suitable"
    NOT_SUITABLE = "notSuitable"
