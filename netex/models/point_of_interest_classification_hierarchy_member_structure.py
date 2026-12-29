from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import VersionedChildStructure
from .point_of_interest_classification_ref_structure import (
    PointOfInterestClassificationRefStructure,
)
from .point_of_interest_hierarchy_ref import PointOfInterestHierarchyRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestClassificationHierarchyMemberStructure(
    VersionedChildStructure
):
    """
    Type for POINT OF INTEREST CLASSIFICATION HIERARCHY MEMBER.

    Attributes:
        point_of_interest_hierarchy_ref:
        parent_classification_ref: Parent POINT OF INTEREST
            CLASSIFICATION for this CLASSIFICATION HIERARCHY member.
        point_of_interest_classification_ref: POINT OF INTEREST
            CLASSIFICATION that is in this classification Hierarchy.
    """

    point_of_interest_hierarchy_ref: PointOfInterestHierarchyRef | None = (
        field(
            default=None,
            metadata={
                "name": "PointOfInterestHierarchyRef",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    parent_classification_ref: PointOfInterestClassificationRefStructure = (
        field(
            metadata={
                "name": "ParentClassificationRef",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            }
        )
    )
    point_of_interest_classification_ref: PointOfInterestClassificationRefStructure = field(
        metadata={
            "name": "PointOfInterestClassificationRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
