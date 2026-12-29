from __future__ import annotations

from dataclasses import dataclass, field

from .log_entry_ref_structure import LogEntryRefStructure
from .name_of_class_log_entry_ref_structure_type import (
    NameOfClassLogEntryRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingBayConditionRefStructure(LogEntryRefStructure):
    """
    Type for a reference to a PARKING BAY CONDITION.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    name_of_ref_class: NameOfClassLogEntryRefStructureType = field(
        default=NameOfClassLogEntryRefStructureType.PARKING_BAY_CONDITION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
