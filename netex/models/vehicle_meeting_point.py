from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_meeting_point_version_structure import (
    VehicleMeetingPointVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleMeetingPoint(VehicleMeetingPointVersionStructure):
    """
    A POINT where passengers can board or alight from vehicles. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
