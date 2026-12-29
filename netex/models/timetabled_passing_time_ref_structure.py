from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_timetabled_passing_time_ref_structure_type import (
    NameOfClassTimetabledPassingTimeRefStructureType,
)
from .passing_time_ref_structure import PassingTimeRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimetabledPassingTimeRefStructure(PassingTimeRefStructure):
    """
    Type for a reference to a TIMETABLED PASSING TIME.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TimetabledPassingTimeRefStructure
    """

    name_of_ref_class: NameOfClassTimetabledPassingTimeRefStructureType = field(
        default=NameOfClassTimetabledPassingTimeRefStructureType.TIMETABLED_PASSING_TIME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
