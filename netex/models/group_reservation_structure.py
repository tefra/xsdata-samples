from __future__ import annotations

from dataclasses import dataclass, field

from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupReservationStructure:
    """
    Used to specify that a travel group has booked a section of the vehicle
    for a part of the journey, and if so under what name. (since SIRI 2.1).

    Attributes:
        name_of_group: Name for which the travel group has made the
            reservation.
        number_of_reserved_seats: Number of seats that the group has
            booked.
    """

    name_of_group: MultilingualString = field(
        metadata={
            "name": "NameOfGroup",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    number_of_reserved_seats: int = field(
        metadata={
            "name": "NumberOfReservedSeats",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
