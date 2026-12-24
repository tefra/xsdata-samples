from __future__ import annotations

from dataclasses import dataclass, field

from .sensor_in_entrance_versioned_child_structure import (
    SensorInEntranceVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SensorInEntrance(SensorInEntranceVersionedChildStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
