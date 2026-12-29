from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_spot_row_ref_structure_type import (
    NameOfClassSpotRowRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotRowRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a SPOT ROW.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SpotRowRefStructure
    """

    name_of_ref_class: NameOfClassSpotRowRefStructureType = field(
        default=NameOfClassSpotRowRefStructureType.SPOT_ROW,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
