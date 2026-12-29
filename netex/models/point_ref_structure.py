from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_point_ref_structure_type import (
    NameOfClassPointRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a POINT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PointRefStructure
    """

    name_of_ref_class: NameOfClassPointRefStructureType = field(
        default=NameOfClassPointRefStructureType.POINT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
