from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_group_of_timing_links_ref_structure_type import (
    NameOfClassGroupOfTimingLinksRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfTimingLinksRefStructure(GroupOfEntitiesRefStructure):
    """
    Type for a reference to a GROUP OF TIMING LINKs.

    Attributes:
        name_of_ref_class: Automatic reference class for
            GroupOfTimingLinksRefStructure
    """

    name_of_ref_class: NameOfClassGroupOfTimingLinksRefStructureType = field(
        default=NameOfClassGroupOfTimingLinksRefStructureType.GROUP_OF_TIMING_LINKS,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
