from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_fleet_ref_structure_type import (
    NameOfClassFleetRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FleetRefStructure(GroupOfEntitiesRefStructure):
    """
    Type for a reference to a FLEET.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FleetRefStructure
    """

    name_of_ref_class: NameOfClassFleetRefStructureType = field(
        default=NameOfClassFleetRefStructureType.FLEET,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
