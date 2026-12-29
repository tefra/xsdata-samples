from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_line_section_ref_structure_type import (
    NameOfClassLineSectionRefStructureType,
)
from .section_ref_structure import SectionRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LineSectionRefStructure(SectionRefStructure):
    """
    Type for a reference to a LINE SECTION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            LineSectionRefStructure
    """

    name_of_ref_class: NameOfClassLineSectionRefStructureType = field(
        default=NameOfClassLineSectionRefStructureType.LINE_SECTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
