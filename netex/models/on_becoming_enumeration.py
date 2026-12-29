from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class OnBecomingEnumeration(StrEnum):
    """
    Allowed values for Becoming Eligible + v1.1.

    Attributes:
        AUTOMATIC: If user becomes eligible, automatically apply
            additional user profile benefits to user, e.g. apply student
            or senior discounts.
        INVITE: If user becomes eligible, invite user to take up
            eligible products. e.g. Invite to buy Senior railcard.
        NO_ACTION: If user becomes eligible,, no automatic measures are
            taken.
        OTHER:
    """

    AUTOMATIC = "automatic"
    INVITE = "invite"
    NO_ACTION = "noAction"
    OTHER = "other"
