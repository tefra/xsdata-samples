from __future__ import annotations

from dataclasses import dataclass

from .type_of_locatable_spot_ref_structure import (
    TypeOfLocatableSpotRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfLocatableSpotRef(TypeOfLocatableSpotRefStructure):
    """
    Reference to a TYPE OF LOCATABLE SPOT. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
