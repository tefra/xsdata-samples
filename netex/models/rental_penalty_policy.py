from __future__ import annotations

from dataclasses import dataclass, field

from .rental_penalty_policy_version_structure import (
    RentalPenaltyPolicyVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RentalPenaltyPolicy(RentalPenaltyPolicyVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
