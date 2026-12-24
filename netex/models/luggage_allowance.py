from __future__ import annotations

from dataclasses import dataclass, field

from .luggage_allowance_version_structure import (
    LuggageAllowanceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LuggageAllowance(LuggageAllowanceVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
