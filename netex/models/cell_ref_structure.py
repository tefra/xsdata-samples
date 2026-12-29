from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_cell_ref_structure_type import (
    NameOfClassCellRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CellRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a CELL.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CellRefStructure
    """

    name_of_ref_class: NameOfClassCellRefStructureType = field(
        default=NameOfClassCellRefStructureType.CELL,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
