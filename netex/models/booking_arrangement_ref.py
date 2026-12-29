from __future__ import annotations

from dataclasses import dataclass

from .booking_arrangement_ref_structure import BookingArrangementRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BookingArrangementRef(BookingArrangementRefStructure):
    """
    Reference to a BOOKING ARRANGEMENT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
