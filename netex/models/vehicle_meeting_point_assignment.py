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
    class Meta:
        namespace = "http://www.netex.org.uk/netex"
