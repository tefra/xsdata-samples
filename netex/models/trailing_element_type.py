from __future__ import annotations

from dataclasses import dataclass, field

from .trailing_element_type_version_structure import (
    TrailingElementTypeVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrailingElementType(TrailingElementTypeVersionStructure):
    """
    A TRAIN ELEMENT TYPE that cannot propel itself, e.g. a railway
    carriage, luggage van, passenger vehicle wagon, etc. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
