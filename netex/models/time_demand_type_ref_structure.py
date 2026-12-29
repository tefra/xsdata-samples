from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_time_demand_type_ref_structure_type import (
    NameOfClassTimeDemandTypeRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimeDemandTypeRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a TIME DEMAND TYPE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TimeDemandTypeRefStructure
    """

    name_of_ref_class: NameOfClassTimeDemandTypeRefStructureType = field(
        default=NameOfClassTimeDemandTypeRefStructureType.TIME_DEMAND_TYPE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
