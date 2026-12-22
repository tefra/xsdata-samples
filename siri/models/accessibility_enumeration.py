from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.ifopt.org.uk/acsb"


class AccessibilityEnumeration(StrEnum):
    """
    Enumeration of values for an accessibility value.
    """

    UNKNOWN = "unknown"
    FALSE = "false"
    TRUE = "true"
