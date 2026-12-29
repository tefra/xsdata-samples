from __future__ import annotations

from dataclasses import dataclass, field

from .infrastructure_link_version_structure import (
    InfrastructureLinkVersionStructure,
)
from .wire_point_ref_structure import WirePointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class WireElementVersionStructure(InfrastructureLinkVersionStructure):
    """
    Type for WIRE ELEMENT.

    Attributes:
        from_point_ref: Identifier of POINT from which Link starts.
        to_point_ref: Identifier of POINT at which Link ends.
    """

    class Meta:
        name = "WireElement_VersionStructure"

    from_point_ref: WirePointRefStructure = field(
        metadata={
            "name": "FromPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    to_point_ref: WirePointRefStructure = field(
        metadata={
            "name": "ToPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
