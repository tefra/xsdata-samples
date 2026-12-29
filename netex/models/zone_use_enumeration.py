from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ZoneUseEnumeration(StrEnum):
    """
    Allowed values for zone use.

    Attributes:
        FORBIDDEN_ZONE: Zone may not be entered. +v1.2.2
        CANNOT_BOARD_AND_ALIGHT_IN_SAME_ZONE: Cannot board and alight
            within the same zone.
        CANNOT_BOARD_IN_ZONE: May not board in zone. +v1.2.2
        CANNOT_ALIGHT_IN_ZONE: May not alight in zone. +v1.2.2
        MUST_BOARD_IN_ZONE: Must board in Zone. +v1.2.2
        MUST_ALIGHT_IN_ZONE: Must alight in zone. +v1.2.2
        PASS_THROUGH_USE_ONLY: May only pass through zone. +v1.2.2
        OTHER: Other rule.
    """

    FORBIDDEN_ZONE = "forbiddenZone"
    CANNOT_BOARD_AND_ALIGHT_IN_SAME_ZONE = "cannotBoardAndAlightInSameZone"
    CANNOT_BOARD_IN_ZONE = "cannotBoardInZone"
    CANNOT_ALIGHT_IN_ZONE = "cannotAlightInZone"
    MUST_BOARD_IN_ZONE = "mustBoardInZone"
    MUST_ALIGHT_IN_ZONE = "mustAlightInZone"
    PASS_THROUGH_USE_ONLY = "passThroughUseOnly"
    OTHER = "other"
