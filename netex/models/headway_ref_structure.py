from __future__ import annotations

from dataclasses import dataclass, field

from .journey_timing_ref_structure import JourneyTimingRefStructure
from .name_of_class_headway_ref_structure_type import (
    NameOfClassHeadwayRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class HeadwayRefStructure(JourneyTimingRefStructure):
    name_of_ref_class: NameOfClassHeadwayRefStructureType = field(
        default=NameOfClassHeadwayRefStructureType.HEADWAY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
