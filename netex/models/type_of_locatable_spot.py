from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_locatable_spot_value_structure import (
    TypeOfLocatableSpotValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfLocatableSpot(TypeOfLocatableSpotValueStructure):
    """
    Classification for LOCATABLE SPOT. +v2.0.

    Attributes:
        id: Identifier of TYPE OF LOCATABLE SPOT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
