from __future__ import annotations

from dataclasses import dataclass

from .group_of_entities_ref_structure_dummy import (
    GroupOfEntitiesRefStructureDummy,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfEntitiesRefStructure(GroupOfEntitiesRefStructureDummy):
    """
    Extending Type for a reference to a GROUP OF ENTITies.
    """
