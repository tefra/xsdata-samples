from __future__ import annotations

from dataclasses import dataclass, field

from .facility_requirement_version_structure import (
    FacilityRequirementVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FacilityRequirement(FacilityRequirementVersionStructure):
    """
    Requirements for carrying passengers.

    Attributes:
        id: Identifier of FACILITY REQUIREMENT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
