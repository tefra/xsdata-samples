from __future__ import annotations

from dataclasses import dataclass, field

from .entrance_sensor_version_structure import EntranceSensorVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EntranceSensor(EntranceSensorVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
