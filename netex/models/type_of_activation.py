from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_activation_value_structure import TypeOfActivationValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfActivation(TypeOfActivationValueStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
