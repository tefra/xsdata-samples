from __future__ import annotations

from dataclasses import dataclass

from .vehicle_service_place_assignment_version_structure import (
    VehicleServicePlaceAssignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleServicePlaceAssignment(
    VehicleServicePlaceAssignmentVersionStructure
):
    """
    The allocation of a place to a MOBILITY SERVICE. +V1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
