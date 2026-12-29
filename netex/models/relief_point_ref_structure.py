from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_relief_point_ref_structure_type import (
    NameOfClassReliefPointRefStructureType,
)
from .timing_point_ref_structure import TimingPointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ReliefPointRefStructure(TimingPointRefStructure):
    """
    Type for a reference to a RELIEF POINT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ReliefPointRefStructure
    """

    name_of_ref_class: NameOfClassReliefPointRefStructureType = field(
        default=NameOfClassReliefPointRefStructureType.RELIEF_POINT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
