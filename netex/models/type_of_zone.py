from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_zone_value_structure import TypeOfZoneValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfZone(TypeOfZoneValueStructure):
    """
    Classification of a ZONE.

    Attributes:
        id: Reference to a TYPE OF ZONE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
