from __future__ import annotations

from dataclasses import dataclass, field

from .point_of_interest_entrance_version_structure import (
    PointOfInterestEntranceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestEntrance(PointOfInterestEntranceVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
