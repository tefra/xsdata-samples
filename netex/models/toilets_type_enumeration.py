from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ToiletsTypeEnumeration(StrEnum):
    """
    Allowed values for Toilet Type.

    Attributes:
        SEATED:
        URINAL:
        SQUAT:
        SEATED_AND_URINAL: Both seated and urinal positions are
            available in the toilet.
    """

    SEATED = "seated"
    URINAL = "urinal"
    SQUAT = "squat"
    SEATED_AND_URINAL = "seatedAndUrinal"
