from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class RefundTypeEnumeration(StrEnum):
    """
    Allowed values for Refunding Type.

    Attributes:
        UNUSED: Refund for unused ticket or pass.
        DELAY: Refund is for delayed journey.
        CANCELLATION: Refund is for cancelled journey.
        PARTIAL_JOURNEY: Refund is for unused section of a journey.
        EARLY_TERMINATION: Partial refund is for early termination of a
            period pass or season ticket.
        CHANGE_OF_GROUP_SIZE: Refund for change of group size.
        OTHER:
    """

    UNUSED = "unused"
    DELAY = "delay"
    CANCELLATION = "cancellation"
    PARTIAL_JOURNEY = "partialJourney"
    EARLY_TERMINATION = "earlyTermination"
    CHANGE_OF_GROUP_SIZE = "changeOfGroupSize"
    OTHER = "other"
