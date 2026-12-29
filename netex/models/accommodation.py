from __future__ import annotations

from dataclasses import dataclass, field

from .accommodation_versioned_child_structure import (
    AccommodationVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Accommodation(AccommodationVersionedChildStructure):
    """
    Allowed combinations of accommodation.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
