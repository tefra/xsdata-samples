from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOnLinkByValueStructure:
    """
    Type for a reference to POINT ON LINK by Distance.

    Attributes:
        distance_from_start: Distance of Point on Link from start of
            LINK.
    """

    distance_from_start: Decimal | None = field(
        default=None,
        metadata={
            "name": "DistanceFromStart",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
