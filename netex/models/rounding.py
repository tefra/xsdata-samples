from __future__ import annotations

from dataclasses import dataclass, field

from .rounding_versioned_structure import RoundingVersionedStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Rounding(RoundingVersionedStructure):
    """
    Parameters describing how the results of calculations are to be rounded
    to the nearest quantum.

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
