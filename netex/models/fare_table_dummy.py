from __future__ import annotations

from dataclasses import dataclass

from .group_of_entities_version_structure import (
    GroupOfEntitiesVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareTableDummy(GroupOfEntitiesVersionStructure):
    class Meta:
        name = "FareTable_Dummy"
        namespace = "http://www.netex.org.uk/netex"
