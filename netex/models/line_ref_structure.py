from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_line_ref_structure_type import (
    NameOfClassLineRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LineRefStructure(VersionOfObjectRefStructure):
    """
    Type for a LINE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            LineRefStructure
    """

    name_of_ref_class: NameOfClassLineRefStructureType = field(
        default=NameOfClassLineRefStructureType.LINE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
