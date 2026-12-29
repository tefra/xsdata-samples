from __future__ import annotations

from dataclasses import dataclass, field

from .overtaking_possibility_version_structure import (
    OvertakingPossibilityVersionStructure,
)
from .point_ref_structure import PointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OvertakingPossibility(OvertakingPossibilityVersionStructure):
    """
    NETWORK RESTRICTION specifying a POINT or a LINK where vehicles of
    specified VEHICLE TYPEs are or are not allowed to overtake each other.

    Attributes:
        overtaking_at_point_ref: Identifier of a point at which two
            vehicles of the specified VEHICLE TYPE may pass.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    overtaking_at_point_ref: PointRefStructure = field(
        metadata={
            "name": "OvertakingAtPointRef",
            "type": "Element",
        }
    )
