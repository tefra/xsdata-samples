from __future__ import annotations

from dataclasses import dataclass, field

from .journey_timing_ref_structure import JourneyTimingRefStructure
from .name_of_class_default_dead_run_run_time_ref_structure_type import (
    NameOfClassDefaultDeadRunRunTimeRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DefaultDeadRunRunTimeRefStructure(JourneyTimingRefStructure):
    """
    Type for a reference to a DEFAULT DEAD RUN RUN TIME.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DefaultDeadRunRunTimeRefStructure
    """

    name_of_ref_class: NameOfClassDefaultDeadRunRunTimeRefStructureType = field(
        default=NameOfClassDefaultDeadRunRunTimeRefStructureType.DEFAULT_DEAD_RUN_RUN_TIME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
