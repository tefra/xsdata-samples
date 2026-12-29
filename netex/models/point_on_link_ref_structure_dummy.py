from __future__ import annotations

from dataclasses import dataclass, field

from .point_ref_structure import PointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOnLinkRefStructureDummy(PointRefStructure):
    """
    Type for a reference to a POINT ON LINK.

    Attributes:
        order: Order of point on link. -v2.0
    """

    class Meta:
        name = "PointOnLinkRefStructure_Dummy"

    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
