from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SubscriptionRenewalPolicyEnumeration(StrEnum):
    """
    Allowed values for SUBSCRIBING Renewal Policy.

    Attributes:
        AUTOMATIC: Renew automatically at end of term.
        MANUAL: Renew on request.
        AUTOMATIC_ON_CONFIRMATION: Confirm and renew automatically at
            end of subscription term.
        NONE: No renewal allowed.
        OTHER:
    """

    AUTOMATIC = "automatic"
    MANUAL = "manual"
    AUTOMATIC_ON_CONFIRMATION = "automaticOnConfirmation"
    NONE = "none"
    OTHER = "other"
