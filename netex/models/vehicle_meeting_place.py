from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_meeting_place_version_structure import (
    VehicleMeetingPlaceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleMeetingPlace(VehicleMeetingPlaceVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
