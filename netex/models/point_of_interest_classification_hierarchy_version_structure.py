from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_version_structure import (
    GroupOfEntitiesVersionStructure,
)
from .point_of_interest_classification_hierarchy_members_rel_structure import (
    PointOfInterestClassificationHierarchyMembersRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestClassificationHierarchyVersionStructure(
    GroupOfEntitiesVersionStructure
):
    """
    Type for POINT OF INTEREST CLASSIFICATION HIERARCHY.

    Attributes:
        members: Members of the POINT OF INTEREST HIERARCHY.
    """

    class Meta:
        name = "PointOfInterestClassificationHierarchy_VersionStructure"

    members: (
        PointOfInterestClassificationHierarchyMembersRelStructure | None
    ) = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
