from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_fare_table_ref_structure_type import (
    NameOfClassFareTableRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareTableRefStructure(GroupOfEntitiesRefStructure):
    """
    Type for Reference to a FARE FARE TABLEs.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FareTableRefStructure
    """

    name_of_ref_class: NameOfClassFareTableRefStructureType = field(
        default=NameOfClassFareTableRefStructureType.FARE_TABLE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
