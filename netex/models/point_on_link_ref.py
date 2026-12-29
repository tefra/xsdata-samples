from __future__ import annotations

from dataclasses import dataclass

from .point_on_link_ref_structure import PointOnLinkRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOnLinkRef(PointOnLinkRefStructure):
    """
    Reference to a POINT ON LINK.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
