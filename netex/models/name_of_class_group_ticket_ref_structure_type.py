from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassGroupTicketRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    GroupTicket.
    """

    GROUP_TICKET = "GroupTicket"
