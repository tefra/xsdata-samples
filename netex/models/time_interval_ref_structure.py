from __future__ import annotations

from dataclasses import dataclass, field

from .fare_interval_ref_structure import FareIntervalRefStructure
from .name_of_class_time_interval_ref_structure_type import (
    NameOfClassTimeIntervalRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimeIntervalRefStructure(FareIntervalRefStructure):
    """
    Type for Reference to a TIME INTERVAL.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TimeIntervalRefStructure
    """

    name_of_ref_class: NameOfClassTimeIntervalRefStructureType = field(
        default=NameOfClassTimeIntervalRefStructureType.TIME_INTERVAL,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
