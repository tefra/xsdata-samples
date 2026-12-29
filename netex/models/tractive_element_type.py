from __future__ import annotations

from dataclasses import dataclass, field

from .tractive_element_type_version_structure import (
    TractiveElementTypeVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TractiveElementType(TractiveElementTypeVersionStructure):
    """
    A TRAIN ELEMENT TYPE that is self-propelled, e.g., a locomotive or
    powered railcar. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
