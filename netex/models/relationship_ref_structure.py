from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class import NameOfClass

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RelationshipRefStructure:
    value: str = field()
    name_of_class: NameOfClass = field(
        metadata={
            "name": "nameOfClass",
            "type": "Attribute",
        }
    )
