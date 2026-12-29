from __future__ import annotations

from dataclasses import dataclass

from .point_of_interest_entrance_ref_structure import (
    PointOfInterestEntranceRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestEntranceRef(PointOfInterestEntranceRefStructure):
    """
    Reference to a POINT OF INTEREST ENTRANCE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
