from __future__ import annotations

from dataclasses import dataclass, field

from .journey_ref_structure import JourneyRefStructure
from .name_of_class_single_journey_ref_structure_type import (
    NameOfClassSingleJourneyRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SingleJourneyRefStructure(JourneyRefStructure):
    name_of_ref_class: NameOfClassSingleJourneyRefStructureType = field(
        default=NameOfClassSingleJourneyRefStructureType.SINGLE_JOURNEY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
