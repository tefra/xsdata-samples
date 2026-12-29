from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_day_type_ref_structure_type import (
    NameOfClassDayTypeRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DayTypeRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a DAY TYPE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DayTypeRefStructure
    """

    name_of_ref_class: NameOfClassDayTypeRefStructureType = field(
        default=NameOfClassDayTypeRefStructureType.DAY_TYPE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
