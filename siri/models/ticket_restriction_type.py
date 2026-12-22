from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.ticket_restriction_enumeration import (
    TicketRestrictionEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TicketRestrictionType:
    """
    Ticket restrictions - TPEG Pti025.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: TicketRestrictionEnumeration = field(
        default=TicketRestrictionEnumeration.UNKNOWN
    )
