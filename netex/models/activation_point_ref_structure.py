from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_activation_point_ref_structure_type import (
    NameOfClassActivationPointRefStructureType,
)
from .point_ref_structure import PointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ActivationPointRefStructure(PointRefStructure):
    """
    Type for a reference to an ACTIVATION POINT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ActivationPointRefStructure
    """

    name_of_ref_class: NameOfClassActivationPointRefStructureType = field(
        default=NameOfClassActivationPointRefStructureType.ACTIVATION_POINT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
