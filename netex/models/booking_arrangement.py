from __future__ import annotations

from dataclasses import dataclass, field

from .booking_arrangement_version_structure import (
    BookingArrangementVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BookingArrangement(BookingArrangementVersionStructure):
    """
    Details of the booking arrangements for a given LINE, STOP, SERVICE
    etc.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
