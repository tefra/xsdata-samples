from __future__ import annotations

from dataclasses import dataclass, field

from .reservation_enumeration import ReservationEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceReservationFacility:
    """
    Classification of RESERVATION FACILITY type - UIC 7037 Code list.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    value: ReservationEnumeration = field(
        default=ReservationEnumeration.UNKNOWN
    )
