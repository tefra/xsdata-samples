from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TicketValidatorEnumeration(StrEnum):
    """
    Allowed value for Ticket Validator.
    """

    PAPER_STAMP = "paperStamp"
    CONTACT_LESS = "contactLess"
    MAGNETIC = "magnetic"
    OTHER = "other"
