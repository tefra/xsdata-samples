from __future__ import annotations

from dataclasses import dataclass, field

from .day_type_ref_structure import DayTypeRefStructure
from .name_of_class_fare_day_type_ref_structure_type import (
    NameOfClassFareDayTypeRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareDayTypeRefStructure(DayTypeRefStructure):
    """
    Type for Reference to a FARE DAY TYPE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FareDayTypeRefStructure
    """

    name_of_ref_class: NameOfClassFareDayTypeRefStructureType = field(
        default=NameOfClassFareDayTypeRefStructureType.FARE_DAY_TYPE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
