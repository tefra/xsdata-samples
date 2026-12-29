from __future__ import annotations

from dataclasses import dataclass, field

from .group_ticket_version_structure import GroupTicketVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupTicket(GroupTicketVersionStructure):
    """
    The number and characteristics of persons entitled to travel including
    the holder of the access right.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
