from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_spot_column_ref_structure_type import (
    NameOfClassSpotColumnRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotColumnRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a SPOT COLUMN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SpotColumnRefStructure
    """

    name_of_ref_class: NameOfClassSpotColumnRefStructureType = field(
        default=NameOfClassSpotColumnRefStructureType.SPOT_COLUMN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
