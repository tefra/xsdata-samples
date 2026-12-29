from __future__ import annotations

from dataclasses import dataclass, field

from .onward_vehicle_meeting_link_ref import OnwardVehicleMeetingLinkRef
from .point_in_journey_pattern_versioned_child_structure import (
    PointInJourneyPatternVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleMeetingPointInPathVersionStructure(
    PointInJourneyPatternVersionedChildStructure
):
    """
    Type for VEHICLE MEETING POINT IN SINGLE JOURNEY PATH .
    """

    class Meta:
        name = "VehicleMeetingPointInPath_VersionStructure"

    onward_vehicle_meeting_link_ref: OnwardVehicleMeetingLinkRef | None = (
        field(
            default=None,
            metadata={
                "name": "OnwardVehicleMeetingLinkRef",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
