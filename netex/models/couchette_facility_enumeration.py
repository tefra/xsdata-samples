from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class CouchetteFacilityEnumeration(StrEnum):
    """
    Allowed values for Couchette Facility: UIC.

    Attributes:
        UNKNOWN:
        T2:
        T3:
        C1:
        C2:
        C4:
        C5: pti23_4_1
        C6:
        WHEELCHAIR:
        OTHER:
    """

    UNKNOWN = "unknown"
    T2 = "T2"
    T3 = "T3"
    C1 = "C1"
    C2 = "C2"
    C4 = "C4"
    C5 = "C5"
    C6 = "C6"
    WHEELCHAIR = "wheelchair"
    OTHER = "other"
