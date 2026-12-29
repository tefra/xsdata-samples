from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class LimitationStatusEnumeration(StrEnum):
    """
    Allowed values for an accessibility value.

    Attributes:
        TRUE: All of PLACE is accessible for criteria.
        FALSE: PLACE is not considered to meet accessibility criteria.
        UNKNOWN: It is not known whether PLACE meets accessibility
            criteria.
        PARTIAL: Some areas of PLACE are not considered to meet
            accessibility criteria.
    """

    TRUE = "true"
    FALSE = "false"
    UNKNOWN = "unknown"
    PARTIAL = "partial"
