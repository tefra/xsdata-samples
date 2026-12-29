from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_journey_part_ref_structure_type import (
    NameOfClassJourneyPartRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyPartRefStructure(GroupOfEntitiesRefStructure):
    """
    Type for a reference to a JOURNEY PART.

    Attributes:
        name_of_ref_class: Automatic reference class for
            JourneyPartRefStructure
    """

    name_of_ref_class: NameOfClassJourneyPartRefStructureType = field(
        default=NameOfClassJourneyPartRefStructureType.JOURNEY_PART,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
