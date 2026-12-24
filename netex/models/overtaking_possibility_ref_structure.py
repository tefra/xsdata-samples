from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_overtaking_possibility_ref_structure_type import (
    NameOfClassOvertakingPossibilityRefStructureType,
)
from .network_restriction_ref_structure import NetworkRestrictionRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OvertakingPossibilityRefStructure(NetworkRestrictionRefStructure):
    name_of_ref_class: NameOfClassOvertakingPossibilityRefStructureType = field(
        default=NameOfClassOvertakingPossibilityRefStructureType.OVERTAKING_POSSIBILITY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
