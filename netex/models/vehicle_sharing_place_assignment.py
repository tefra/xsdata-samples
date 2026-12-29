from __future__ import annotations

from dataclasses import dataclass

from .vehicle_sharing_place_assignment_version_structure import (
    VehicleSharingPlaceAssignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleSharingPlaceAssignment(
    VehicleSharingPlaceAssignmentVersionStructure
):
    """
    The allocation of a VEHICLE SHARING AREA to any vehicle sharing or
    rental service. +V1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
