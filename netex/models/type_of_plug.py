from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_plug_value_structure import TypeOfPlugValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfPlug(TypeOfPlugValueStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
