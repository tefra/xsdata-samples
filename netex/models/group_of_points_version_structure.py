from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_version_structure import (
    GroupOfEntitiesVersionStructure,
)
from .point_refs_rel_structure import PointRefsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfPointsVersionStructure(GroupOfEntitiesVersionStructure):
    """
    Type for GROUP OF POINTs.

    Attributes:
        members: POINTs in GROUP OF POINTs.
    """

    class Meta:
        name = "GroupOfPoints_VersionStructure"

    members: PointRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
