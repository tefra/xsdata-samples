from __future__ import annotations

from dataclasses import dataclass, field

from .passenger_carrying_requirement_version_structure import (
    PassengerCarryingRequirementVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerCarryingRequirement(
    PassengerCarryingRequirementVersionStructure
):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
