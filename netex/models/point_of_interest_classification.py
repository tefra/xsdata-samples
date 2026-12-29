from __future__ import annotations

from dataclasses import dataclass, field

from .point_of_interest_classification_version_structure import (
    PointOfInterestClassificationVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestClassification(
    PointOfInterestClassificationVersionStructure
):
    """
    Classification of a POINT OF INTEREST.

    Attributes:
        id: Identifier of a POINT OF INTEREST CLASSIFICATION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
