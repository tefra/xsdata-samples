from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_wheelchair_value_structure import TypeOfWheelchairValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfWheelchair(TypeOfWheelchairValueStructure):
    """
    Classification for TYPE OF WHEELCHAIR. +v2.0.

    Attributes:
        id: Identifier of TYPE OF WHEELCHAIR,
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
