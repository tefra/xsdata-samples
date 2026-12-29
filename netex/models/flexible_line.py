from __future__ import annotations

from dataclasses import dataclass, field

from .flexible_line_version_structure import FlexibleLineVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexibleLine(FlexibleLineVersionStructure):
    """
    A group of FLEXIBLE ROUTEs of which is generally known to the public by
    a similar name or number and which have common booking arrangements.

    DEPRECATED: please use LINE instead. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
