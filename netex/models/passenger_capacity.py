from __future__ import annotations

from dataclasses import dataclass, field

from .passenger_capacity_structure import PassengerCapacityStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerCapacity(PassengerCapacityStructure):
    """
    Total number of passengers that can be carried by a VEHICLE of this
    type.

    Attributes:
        id: Identifier of PASSENGER CAPACITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
