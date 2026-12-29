from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_taxi_service_place_assignment_ref_structure_type import (
    NameOfClassTaxiServicePlaceAssignmentRefStructureType,
)
from .vehicle_service_place_assignment_ref_structure import (
    VehicleServicePlaceAssignmentRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TaxiServicePlaceAssignmentRefStructure(
    VehicleServicePlaceAssignmentRefStructure
):
    """
    Type for a reference to a TAXI SERVICE PLACE ASSIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TaxiServicePlaceAssignmentRefStructure
    """

    name_of_ref_class: NameOfClassTaxiServicePlaceAssignmentRefStructureType = field(
        default=NameOfClassTaxiServicePlaceAssignmentRefStructureType.TAXI_SERVICE_PLACE_ASSIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
