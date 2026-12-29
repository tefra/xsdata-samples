from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_journey_ref_structure_type import (
    NameOfClassVehicleJourneyRefStructureType,
)
from .vehicle_journey_ref_structure import VehicleJourneyRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class NormalDatedVehicleJourneyRefStructure(VehicleJourneyRefStructure):
    """
    Type for a reference to a NORMAL DATED VEHICLE JOURNEY.

    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    name_of_ref_class: NameOfClassVehicleJourneyRefStructureType = field(
        default=NameOfClassVehicleJourneyRefStructureType.NORMAL_DATED_VEHICLE_JOURNEY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
