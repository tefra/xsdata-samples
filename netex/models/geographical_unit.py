from __future__ import annotations

from dataclasses import dataclass, field

from .geographical_unit_version_structure import (
    GeographicalUnitVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeographicalUnit(GeographicalUnitVersionStructure):
    """
    A factor influencing access rights definition or calculation of prices.

    Attributes:
        id: Identifier of a GEOGRAPHICAL UNIT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
