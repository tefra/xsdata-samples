from __future__ import annotations

from dataclasses import dataclass, field

from .individual_traveller_version_structure import (
    IndividualTravellerVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class IndividualTraveller(IndividualTravellerVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
