from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_general_group_of_entities_ref_structure_type import (
    NameOfClassGeneralGroupOfEntitiesRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeneralGroupOfEntitiesRefStructure(GroupOfEntitiesRefStructure):
    """
    Type for a reference to a GENERAL GROUP OF ENTITies.

    Attributes:
        name_of_ref_class: Automatic reference class for
            GeneralGroupOfEntitiesRefStructure
    """

    name_of_ref_class: NameOfClassGeneralGroupOfEntitiesRefStructureType = field(
        default=NameOfClassGeneralGroupOfEntitiesRefStructureType.GENERAL_GROUP_OF_ENTITIES,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
