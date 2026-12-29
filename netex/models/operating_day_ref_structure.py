from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_operating_day_ref_structure_type import (
    NameOfClassOperatingDayRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OperatingDayRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to an OPERATING DAY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            OperatingDayRefStructure
    """

    name_of_ref_class: NameOfClassOperatingDayRefStructureType = field(
        default=NameOfClassOperatingDayRefStructureType.OPERATING_DAY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
