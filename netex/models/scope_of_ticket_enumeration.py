from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ScopeOfTicketEnumeration(StrEnum):
    """
    Allowed values for Scope of Ticket.
    """

    UNKNOWN = "unknown"
    LOCAL_TICKET = "localTicket"
    NATIONAL_TICKET = "nationalTicket"
    INTERNATIONAL_TICKET = "internationalTicket"
