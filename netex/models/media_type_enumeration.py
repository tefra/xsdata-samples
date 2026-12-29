from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class MediaTypeEnumeration(StrEnum):
    """
    Allowed values for MediaType.

    Attributes:
        NONE:
        PAPER_TICKET:
        PAPER_TICKET_WITH_COUPONS:
        COUPON:
        SELF_PRINT_PAPER_TICKET:
        SMART_CARD:
        MOBILE_APP:
        LICENCE_PLATE: Travel document is licence plate. +v1.2.2
        CARD:
        MMS:
        SMS:
        OTHER:
    """

    NONE = "none"
    PAPER_TICKET = "paperTicket"
    PAPER_TICKET_WITH_COUPONS = "paperTicketWithCoupons"
    COUPON = "coupon"
    SELF_PRINT_PAPER_TICKET = "selfPrintPaperTicket"
    SMART_CARD = "smartCard"
    MOBILE_APP = "mobileApp"
    LICENCE_PLATE = "licencePlate"
    CARD = "card"
    MMS = "mms"
    SMS = "sms"
    OTHER = "other"
