from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_group_of_single_journeys_ref_structure_type import (
    NameOfClassGroupOfSingleJourneysRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfSingleJourneysRefStructure(GroupOfEntitiesRefStructure):
    """
    Type for a reference to a GROUP OF SINGLE JOURNEYs.

    Attributes:
        name_of_ref_class: Automatic reference class for
            GroupOfSingleJourneysRefStructure
    """

    name_of_ref_class: NameOfClassGroupOfSingleJourneysRefStructureType = field(
        default=NameOfClassGroupOfSingleJourneysRefStructureType.GROUP_OF_SINGLE_JOURNEYS,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
