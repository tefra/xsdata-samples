from __future__ import annotations

from dataclasses import dataclass, field

from .spot_sensor_version_structure import SpotSensorVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotSensor(SpotSensorVersionStructure):
    """
    An EQUIPMENT used to monitor use of a LOCATABLE SPOT such as a
    passenger seat. +v2.0.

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
