from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_driver_trip_time_ref_structure_type import (
    NameOfClassDriverTripTimeRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DriverTripTimeRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassDriverTripTimeRefStructureType = field(
        default=NameOfClassDriverTripTimeRefStructureType.DRIVER_TRIP_TIME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
