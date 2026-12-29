from __future__ import annotations

from dataclasses import dataclass, field

from .sensor_in_entrance_versioned_child_structure import (
    SensorInEntranceVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SensorInEntrance(SensorInEntranceVersionedChildStructure):
    """
    Use of a specific ENTRANCE SENSOR to monitor a specific DECK ENTRANCE.
    +v2.0.

    Attributes:
        id: Identifier of SENSOR IN ENTRANCE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
