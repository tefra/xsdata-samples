from __future__ import annotations

from dataclasses import dataclass, field

from .point_of_interest_entrance_version_structure import (
    PointOfInterestEntranceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestEntrance(PointOfInterestEntranceVersionStructure):
    """
    Specialisation of ENTRANCE of ENTRANCE for a passenger to a POINT OF
    INTEREST.

    Attributes:
        id: Identifier of POINT OF INTEREST ENTRANCE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
