from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_driver_trip_ref_structure_type import (
    NameOfClassDriverTripRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DriverTripRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a DRIVER TRIP.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DriverTripRefStructure
    """

    name_of_ref_class: NameOfClassDriverTripRefStructureType = field(
        default=NameOfClassDriverTripRefStructureType.DRIVER_TRIP,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
