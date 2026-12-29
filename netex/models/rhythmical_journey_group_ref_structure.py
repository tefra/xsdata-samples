from __future__ import annotations

from dataclasses import dataclass, field

from .journey_frequency_group_ref_structure import (
    JourneyFrequencyGroupRefStructure,
)
from .name_of_class_rhythmical_journey_group_ref_structure_type import (
    NameOfClassRhythmicalJourneyGroupRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RhythmicalJourneyGroupRefStructure(JourneyFrequencyGroupRefStructure):
    """
    Type for a reference to a RHYTHMICAL JOURNEY GROUP.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RhythmicalJourneyGroupRefStructure
    """

    name_of_ref_class: NameOfClassRhythmicalJourneyGroupRefStructureType = field(
        default=NameOfClassRhythmicalJourneyGroupRefStructureType.RHYTHMICAL_JOURNEY_GROUP,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
