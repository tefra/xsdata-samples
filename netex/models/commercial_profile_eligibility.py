from __future__ import annotations

from dataclasses import dataclass, field

from .commercial_profile_eligibility_versioned_child_structure import (
    CommercialProfileEligibilityVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CommercialProfileEligibility(
    CommercialProfileEligibilityVersionedChildStructure
):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
