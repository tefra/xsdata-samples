from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_pooling_meeting_place_version_structure import (
    VehiclePoolingMeetingPlaceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePoolingMeetingPlace(VehiclePoolingMeetingPlaceVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
