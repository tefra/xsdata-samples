from __future__ import annotations

from dataclasses import dataclass, field

from .journey_pattern_ref_structure import JourneyPatternRefStructure
from .name_of_class_dead_run_journey_pattern_ref_structure_type import (
    NameOfClassDeadRunJourneyPatternRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeadRunJourneyPatternRefStructure(JourneyPatternRefStructure):
    """
    Type for a reference to a DEAD RUN JOURNEY PATTERN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DeadRunJourneyPatternRefStructure
    """

    name_of_ref_class: NameOfClassDeadRunJourneyPatternRefStructureType = field(
        default=NameOfClassDeadRunJourneyPatternRefStructureType.DEAD_RUN_JOURNEY_PATTERN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
