from __future__ import annotations

from dataclasses import dataclass, field

from .entrance_sensor_version_structure import EntranceSensorVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EntranceSensor(EntranceSensorVersionStructure):
    """
    AN EQUIPMENT used to monitor or count passengers using a PASSENGER
    ENTRANCE. +v2.0.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
