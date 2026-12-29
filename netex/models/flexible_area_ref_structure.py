from __future__ import annotations

from dataclasses import dataclass, field

from .flexible_quay_ref_structure import FlexibleQuayRefStructure
from .name_of_class_flexible_area_ref_structure_type import (
    NameOfClassFlexibleAreaRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexibleAreaRefStructure(FlexibleQuayRefStructure):
    """
    Type for reference to a FLEXIBLE AREA.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FlexibleAreaRefStructure
    """

    name_of_ref_class: NameOfClassFlexibleAreaRefStructureType = field(
        default=NameOfClassFlexibleAreaRefStructureType.FLEXIBLE_AREA,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
