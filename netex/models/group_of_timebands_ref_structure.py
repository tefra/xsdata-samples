from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_group_of_timebands_ref_structure_type import (
    NameOfClassGroupOfTimebandsRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfTimebandsRefStructure(GroupOfEntitiesRefStructure):
    """
    Type for a reference to a GROUP OF TIMEBANDs.

    Attributes:
        name_of_ref_class: Automatic reference class for
            GroupOfTimebandsRefStructure
    """

    name_of_ref_class: NameOfClassGroupOfTimebandsRefStructureType = field(
        default=NameOfClassGroupOfTimebandsRefStructureType.GROUP_OF_TIMEBANDS,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
