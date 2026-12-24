from __future__ import annotations

from dataclasses import dataclass, field

from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupReservationStructure:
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
