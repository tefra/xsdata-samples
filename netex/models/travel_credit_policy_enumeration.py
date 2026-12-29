from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TravelCreditPolicyEnumeration(StrEnum):
    """
    Allowed values for Credit Policy.

    Attributes:
        ALLOW_TRAVEL: Policy if credit threshold is exceeded is still to
            allow further travel.
        BLOCK_ALL_TRAVEL: Policy if credit threshold is exceeded is to
            block all travel by user.
        BLOCK_PAY_AS_YOU_GO_TRAVEL: Policy if credit threshold is
            exceeded is to block on demand travel, but still permit
            period pass travel.
        OTHER:
    """

    ALLOW_TRAVEL = "allowTravel"
    BLOCK_ALL_TRAVEL = "blockAllTravel"
    BLOCK_PAY_AS_YOU_GO_TRAVEL = "blockPayAsYouGoTravel"
    OTHER = "other"
