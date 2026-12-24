from __future__ import annotations

from dataclasses import dataclass, field

from .single_journey_path_version_structure import (
    SingleJourneyPathVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SingleJourneyPath(SingleJourneyPathVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
