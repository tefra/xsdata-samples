from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_stop_area_ref_structure_type import (
    NameOfClassStopAreaRefStructureType,
)
from .zone_ref_structure import ZoneRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StopAreaRefStructure(ZoneRefStructure):
    """
    Type for a reference to a STOP AREA.

    Attributes:
        name_of_ref_class: Automatic reference class for
            StopAreaRefStructure
    """

    name_of_ref_class: NameOfClassStopAreaRefStructureType = field(
        default=NameOfClassStopAreaRefStructureType.STOP_AREA,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
