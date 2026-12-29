from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TravelBillingPolicyEnumeration(StrEnum):
    """
    Allowed values for Billing Policy.

    Attributes:
        BILL_AS_YOU_GO: Bill for use immediately on incurring travel.
        BILL_ON_THRESHOLD: Only raise bill when threshold is reached
        BILL_AT_FARE_DAY_END: Bill at end of every fare day.
        BILL_AT_PERIOD_END: Bill at end of a specified period.
    """

    BILL_AS_YOU_GO = "billAsYouGo"
    BILL_ON_THRESHOLD = "billOnThreshold"
    BILL_AT_FARE_DAY_END = "billAtFareDayEnd"
    BILL_AT_PERIOD_END = "billAtPeriodEnd"
