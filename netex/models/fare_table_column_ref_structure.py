from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_fare_table_column_ref_structure_type import (
    NameOfClassFareTableColumnRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareTableColumnRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a FARE FARE TABLE COLUMN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FareTableColumnRefStructure
    """

    name_of_ref_class: NameOfClassFareTableColumnRefStructureType = field(
        default=NameOfClassFareTableColumnRefStructureType.FARE_TABLE_COLUMN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
