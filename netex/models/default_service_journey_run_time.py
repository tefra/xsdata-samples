from __future__ import annotations

from dataclasses import dataclass, field

from .default_service_journey_run_time_versioned_child_structure import (
    DefaultServiceJourneyRunTimeVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DefaultServiceJourneyRunTime(
    DefaultServiceJourneyRunTimeVersionedChildStructure
):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
