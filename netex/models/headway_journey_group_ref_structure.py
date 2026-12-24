from __future__ import annotations

from dataclasses import dataclass, field

from .journey_frequency_group_ref_structure import (
    JourneyFrequencyGroupRefStructure,
)
from .name_of_class_headway_journey_group_ref_structure_type import (
    NameOfClassHeadwayJourneyGroupRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class HeadwayJourneyGroupRefStructure(JourneyFrequencyGroupRefStructure):
    name_of_ref_class: NameOfClassHeadwayJourneyGroupRefStructureType = field(
        default=NameOfClassHeadwayJourneyGroupRefStructureType.HEADWAY_JOURNEY_GROUP,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
