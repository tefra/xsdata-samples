from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_pool_of_vehicles_ref_structure_type import (
    NameOfClassPoolOfVehiclesRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PoolOfVehiclesRefStructure(GroupOfEntitiesRefStructure):
    """
    Type for Reference to an POOL OF VEHICLEs ZONE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PoolOfVehiclesRefStructure
    """

    name_of_ref_class: NameOfClassPoolOfVehiclesRefStructureType = field(
        default=NameOfClassPoolOfVehiclesRefStructureType.POOL_OF_VEHICLES,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
