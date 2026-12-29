from __future__ import annotations

from dataclasses import dataclass, field

from .fare_table_ref_structure import FareTableRefStructure
from .name_of_class_standard_fare_table_ref_structure_type import (
    NameOfClassStandardFareTableRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StandardFareTableRefStructure(FareTableRefStructure):
    """
    Type for Reference to a FARE STANDARD FARE TABLE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            StandardFareTableRefStructure
    """

    name_of_ref_class: NameOfClassStandardFareTableRefStructureType = field(
        default=NameOfClassStandardFareTableRefStructureType.STANDARD_FARE_TABLE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
