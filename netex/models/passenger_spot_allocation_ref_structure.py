from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_passenger_spot_allocation_ref_structure_type import (
    NameOfClassPassengerSpotAllocationRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerSpotAllocationRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a PASSENGER SPOT ALLOCATION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PassengerSpotAllocationRefStructure
    """

    name_of_ref_class: NameOfClassPassengerSpotAllocationRefStructureType = field(
        default=NameOfClassPassengerSpotAllocationRefStructureType.PASSENGER_SPOT_ALLOCATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
