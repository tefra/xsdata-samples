from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ParkingLayoutEnumeration(StrEnum):
    """
    Allowed values for PARKING Layout types.

    Attributes:
        COVERED:
        OPEN_SPACE:
        MULTISTOREY:
        UNDERGROUND:
        ROADSIDE:
        UNDEFINED:
        OTHER:
        ON_PAVEMENT: Car park at ground level. +v1.2.2
        CYCLE_HIRE: DEPRECATED - use onPavement instead. -v1.2.2
    """

    COVERED = "covered"
    OPEN_SPACE = "openSpace"
    MULTISTOREY = "multistorey"
    UNDERGROUND = "underground"
    ROADSIDE = "roadside"
    UNDEFINED = "undefined"
    OTHER = "other"
    ON_PAVEMENT = "onPavement"
    CYCLE_HIRE = "cycleHire"
