from __future__ import annotations

from dataclasses import dataclass, field

from .relief_opportunity_version_structure import (
    ReliefOpportunityVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ReliefOpportunity(ReliefOpportunityVersionStructure):
    """
    A time in a BLOCK where a vehicle passes a RELIEF POINT.

    This opportunity may or may not be actually used for a relief.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
