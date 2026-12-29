from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_border_point_ref_structure_type import (
    NameOfClassBorderPointRefStructureType,
)
from .timing_point_ref_structure import TimingPointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BorderPointRefStructure(TimingPointRefStructure):
    """
    Type for a reference to a BORDER POINT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            BorderPointRefStructure
    """

    name_of_ref_class: NameOfClassBorderPointRefStructureType = field(
        default=NameOfClassBorderPointRefStructureType.BORDER_POINT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
