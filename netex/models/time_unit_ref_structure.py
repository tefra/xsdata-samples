from __future__ import annotations

from dataclasses import dataclass, field

from .fare_unit_ref_structure import FareUnitRefStructure
from .name_of_class_time_unit_ref_structure_type import (
    NameOfClassTimeUnitRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimeUnitRefStructure(FareUnitRefStructure):
    name_of_ref_class: NameOfClassTimeUnitRefStructureType = field(
        default=NameOfClassTimeUnitRefStructureType.TIME_UNIT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
