from __future__ import annotations

from dataclasses import dataclass, field

from .residential_qualification_eligibility_versioned_child_structure import (
    ResidentialQualificationEligibilityVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ResidentialQualificationEligibility(
    ResidentialQualificationEligibilityVersionedChildStructure
):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
