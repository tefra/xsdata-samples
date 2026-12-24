from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_wheelchair_value_structure import TypeOfWheelchairValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfWheelchair(TypeOfWheelchairValueStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
