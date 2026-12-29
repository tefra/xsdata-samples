from __future__ import annotations

from dataclasses import dataclass

from .vehicle_meeting_point_assignment_version_structure import (
    VehicleMeetingPointAssignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleMeetingPointAssignment(
    VehicleMeetingPointAssignmentVersionStructure
):
    """
    The allocation of a VEHICLE MEETING POINT to a SITE COMPONENT or
    ADDRESSABLE PLACE (for vehicle pooling or vehicle sharing purposes).
    +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
