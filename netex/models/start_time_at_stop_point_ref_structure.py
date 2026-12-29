from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class import NameOfClass
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StartTimeAtStopPointRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a START TIME AT STOP POINT.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    name_of_ref_class: NameOfClass = field(
        default=NameOfClass.START_TIME_AT_STOP_POINT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
