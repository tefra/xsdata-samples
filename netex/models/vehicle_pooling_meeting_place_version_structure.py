from __future__ import annotations

from dataclasses import dataclass

from .vehicle_meeting_place_version_structure import (
    VehicleMeetingPlaceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePoolingMeetingPlaceVersionStructure(
    VehicleMeetingPlaceVersionStructure
):
    """
    Type for VEHICLE POOLING MEETING PLACE.
    """

    class Meta:
        name = "VehiclePoolingMeetingPlace_VersionStructure"
