from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class CoveredEnumeration(StrEnum):
    """
    Allowed values for covered.

    Attributes:
        INDOORS:
        OUTDOORS:
        COVERED:
        MIXED:
        UNKNOWN:
        TRUE: Value to be used, if covered is used as a "boolean".
            Equals covered. Deprecated. -v2.0
        FALSE: Value to be used, if covered is used as a "boolean".
            Equals outdoors. Deprecated. -v2.0
    """

    INDOORS = "indoors"
    OUTDOORS = "outdoors"
    COVERED = "covered"
    MIXED = "mixed"
    UNKNOWN = "unknown"
    TRUE = "true"
    FALSE = "false"
