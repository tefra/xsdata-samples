from __future__ import annotations

from dataclasses import dataclass, field

from .scheduled_stop_point_version_structure import (
    ScheduledStopPointVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ScheduledStopPoint(ScheduledStopPointVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
