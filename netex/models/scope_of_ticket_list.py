from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .scope_of_ticket_enumeration import ScopeOfTicketEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ScopeOfTicketList:
    """
    List of SCOPEs of TICKET.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    value: Sequence[ScopeOfTicketEnumeration] = field(
        default_factory=list,
        metadata={
            "tokens": True,
        },
    )
