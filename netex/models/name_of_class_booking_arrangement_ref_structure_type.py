from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassBookingArrangementRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    BookingArrangement.
    """

    BOOKING_ARRANGEMENT = "BookingArrangement"
    SERVICE_BOOKING_ARRANGEMENT = "ServiceBookingArrangement"
