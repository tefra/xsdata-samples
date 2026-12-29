from __future__ import annotations

from dataclasses import dataclass, field

from .point_of_interest_space_version_structure import (
    PointOfInterestSpaceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestSpace(PointOfInterestSpaceVersionStructure):
    """
    A PLACE within a POINT OF INTEREST.

    Attributes:
        id: Identifier of POINT OF INTEREST SPACE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
