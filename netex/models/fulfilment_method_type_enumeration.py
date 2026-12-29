from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class FulfilmentMethodTypeEnumeration(StrEnum):
    """
    Allowed values for FULFILMENT METHOD.

    Type.
    """

    TICKET_OFFICE = "ticketOffice"
    TICKET_MACHINE = "ticketMachine"
    CONDUCTOR = "conductor"
    AGENT = "agent"
    POST = "post"
    COURIER = "courier"
    SELFPRINT = "selfprint"
    SMS = "sms"
    EMAIL = "email"
    TOP_UP_DEVICE = "topUpDevice"
    VALIDATOR = "validator"
    MOBILE_APP = "mobileApp"
    OTHER = "other"
