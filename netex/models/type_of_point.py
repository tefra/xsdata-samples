from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_point_value_structure import TypeOfPointValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfPoint(TypeOfPointValueStructure):
    """
    A classification of POINTs according to their functional purpose.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
