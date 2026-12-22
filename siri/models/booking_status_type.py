from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.booking_status_enumeration import BookingStatusEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class BookingStatusType:
    """
    Booking Status - TPEG Pti024.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: BookingStatusEnumeration = field(
        default=BookingStatusEnumeration.UNKNOWN
    )
