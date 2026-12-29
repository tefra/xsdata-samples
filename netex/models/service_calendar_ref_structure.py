from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_service_calendar_ref_structure_type import (
    NameOfClassServiceCalendarRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceCalendarRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a SERVICE CALENDAR.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ServiceCalendarRefStructure
    """

    name_of_ref_class: NameOfClassServiceCalendarRefStructureType = field(
        default=NameOfClassServiceCalendarRefStructureType.SERVICE_CALENDAR,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
