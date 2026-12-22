from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class EndTimeStatusEnumeration(StrEnum):
    """
    Allowed values for EndTime Status.
    """

    UNDEFINED = "undefined"
    LONG_TERM = "longTerm"
    SHORT_TERM = "shortTerm"
