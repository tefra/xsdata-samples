from __future__ import annotations

from dataclasses import dataclass

from .vehicle_pooling_place_assignment_version_structure import (
    VehiclePoolingPlaceAssignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePoolingPlaceAssignment(
    VehiclePoolingPlaceAssignmentVersionStructure
):
    """
    The allocation of a VEHICLE POOLING SERVICE to a VEHICLE POOLING
    PARKING AREA or a VEHICLE POOLING MEETING PLACE. +V1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
