from __future__ import annotations

from dataclasses import dataclass, field

from .point_of_interest_classification_hierarchy_version_structure import (
    PointOfInterestClassificationHierarchyVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestClassificationHierarchy(
    PointOfInterestClassificationHierarchyVersionStructure
):
    """
    A logical hierarchy for organizing POINT OF INTEREST CLASSIFICATIONs.

    A POINT OF INTEREST CLASSIFICATION can belong to more than one
    hierarchy.

    Attributes:
        id: Identifier of POINT OF INTEREST HIERARCHY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
