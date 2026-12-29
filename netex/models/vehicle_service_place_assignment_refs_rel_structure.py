from __future__ import annotations

from dataclasses import dataclass, field

from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .taxi_service_place_assignment_ref import TaxiServicePlaceAssignmentRef
from .vehicle_pooling_place_assignment_ref import (
    VehiclePoolingPlaceAssignmentRef,
)
from .vehicle_service_place_assignment_ref import (
    VehicleServicePlaceAssignmentRef,
)
from .vehicle_sharing_place_assignment_ref import (
    VehicleSharingPlaceAssignmentRef,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleServicePlaceAssignmentRefsRelStructure(
    OneToManyRelationshipStructure
):
    """
    Type for a list of VEHICLE SERVICE PLACE ASSIGNMENTs. +v1.2.2.
    """

    class Meta:
        name = "vehicleServicePlaceAssignmentRefs_RelStructure"

    vehicle_service_place_assignment_ref: (
        VehiclePoolingPlaceAssignmentRef
        | VehicleSharingPlaceAssignmentRef
        | TaxiServicePlaceAssignmentRef
        | VehicleServicePlaceAssignmentRef
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "VehiclePoolingPlaceAssignmentRef",
                    "type": VehiclePoolingPlaceAssignmentRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleSharingPlaceAssignmentRef",
                    "type": VehicleSharingPlaceAssignmentRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TaxiServicePlaceAssignmentRef",
                    "type": TaxiServicePlaceAssignmentRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleServicePlaceAssignmentRef",
                    "type": VehicleServicePlaceAssignmentRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        }
    )
