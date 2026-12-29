from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_crew_base_ref_structure_type import (
    NameOfClassCrewBaseRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CrewBaseRefStructure(GroupOfEntitiesRefStructure):
    """
    Type for a reference to a CREW BASE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CrewBaseRefStructure
    """

    name_of_ref_class: NameOfClassCrewBaseRefStructureType = field(
        default=NameOfClassCrewBaseRefStructureType.CREW_BASE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
