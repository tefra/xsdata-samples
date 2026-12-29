from __future__ import annotations

from dataclasses import dataclass

from .vehicle_service_place_assignment_ref_structure import (
    VehicleServicePlaceAssignmentRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleServicePlaceAssignmentRef(
    VehicleServicePlaceAssignmentRefStructure
):
    """
    Reference to a VEHICLE SERVICE PLACE ASSIGNMENT. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
