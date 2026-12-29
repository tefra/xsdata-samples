from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .taxi_service_place_assignment import TaxiServicePlaceAssignment
from .vehicle_pooling_place_assignment import VehiclePoolingPlaceAssignment
from .vehicle_sharing_place_assignment import VehicleSharingPlaceAssignment

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleServicePlaceAssignmentsRelStructure(
    OneToManyRelationshipStructure
):
    """
    Type for a list of VEHICLE SERVICE PLACE ASSIGNMENTs. +v1.2.2.
    """

    class Meta:
        name = "vehicleServicePlaceAssignments_RelStructure"

    vehicle_sharing_place_assignment_or_vehicle_pooling_place_assignment_or_taxi_service_place_assignment: Sequence[
        VehicleSharingPlaceAssignment
        | VehiclePoolingPlaceAssignment
        | TaxiServicePlaceAssignment
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "VehicleSharingPlaceAssignment",
                    "type": VehicleSharingPlaceAssignment,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehiclePoolingPlaceAssignment",
                    "type": VehiclePoolingPlaceAssignment,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TaxiServicePlaceAssignment",
                    "type": TaxiServicePlaceAssignment,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
