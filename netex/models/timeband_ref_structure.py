from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_timeband_ref_structure_type import (
    NameOfClassTimebandRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimebandRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a TIMEBAND.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TimebandRefStructure
    """

    name_of_ref_class: NameOfClassTimebandRefStructureType = field(
        default=NameOfClassTimebandRefStructureType.TIMEBAND,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
