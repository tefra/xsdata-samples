from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TransportZoneUseEnumeration(StrEnum):
    """
    Allowed values for Zone Use. +v1.2.2.

    Attributes:
        ALL_USES_ALLOWED:
        FORBIDDEN_ZONE:
        CANNOT_PICK_UP_AND_DROP_OFF_IN_SAME_ZONE:
        CANNOT_PICK_UP_IN_ZONE:
        CANNOT_DROP_OFF_IN_ZONE:
        MUST_PICK_UP_IN_ZONE:
        MUST_DROP_OFF_IN_ZONE:
        MUST_PICK_UP_AND_DROP_OFF_IN_SAME_ZONE:
        NO_PASS_THROUGH:
        PASS_THROUGH_USE_ONLY:
        MUST_PICK_UP_AND_DROP_OFF_AT_SAME_STOP: Zones where vehicles
            must be returned to the same stop. +v2.0
        OTHER:
    """

    ALL_USES_ALLOWED = "allUsesAllowed"
    FORBIDDEN_ZONE = "forbiddenZone"
    CANNOT_PICK_UP_AND_DROP_OFF_IN_SAME_ZONE = (
        "cannotPickUpAndDropOffInSameZone"
    )
    CANNOT_PICK_UP_IN_ZONE = "cannotPickUpInZone"
    CANNOT_DROP_OFF_IN_ZONE = "cannotDropOffInZone"
    MUST_PICK_UP_IN_ZONE = "mustPickUpInZone"
    MUST_DROP_OFF_IN_ZONE = "mustDropOffInZone"
    MUST_PICK_UP_AND_DROP_OFF_IN_SAME_ZONE = "mustPickUpAndDropOffInSameZone"
    NO_PASS_THROUGH = "noPassThrough"
    PASS_THROUGH_USE_ONLY = "passThroughUseOnly"
    MUST_PICK_UP_AND_DROP_OFF_AT_SAME_STOP = "mustPickUpAndDropOffAtSameStop"
    OTHER = "other"
