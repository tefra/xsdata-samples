from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_time_demand_profile_ref_structure_type import (
    NameOfClassTimeDemandProfileRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimeDemandProfileRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a TIME DEMAND PROFILE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TimeDemandProfileRefStructure
    """

    name_of_ref_class: NameOfClassTimeDemandProfileRefStructureType = field(
        default=NameOfClassTimeDemandProfileRefStructureType.TIME_DEMAND_PROFILE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
