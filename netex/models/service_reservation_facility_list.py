from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .reservation_enumeration import ReservationEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceReservationFacilityList:
    """
    List of RESERVATION FACILITies UIC 7037 Code list.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    value: Sequence[ReservationEnumeration] = field(
        default_factory=list,
        metadata={
            "tokens": True,
        },
    )
