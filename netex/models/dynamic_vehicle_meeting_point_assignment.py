from __future__ import annotations

from dataclasses import dataclass

from .dynamic_vehicle_meeting_point_assignment_version_structure import (
    DynamicVehicleMeetingPointAssignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DynamicVehicleMeetingPointAssignment(
    DynamicVehicleMeetingPointAssignmentVersionStructure
):
    """
    Dynamic allocation of a VEHICLE MEETING ASSIGNMENT. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
