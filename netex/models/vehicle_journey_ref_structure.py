from __future__ import annotations

from dataclasses import dataclass, field

from .journey_ref_structure import JourneyRefStructure
from .name_of_class_vehicle_journey_ref_structure_type import (
    NameOfClassVehicleJourneyRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleJourneyRefStructure(JourneyRefStructure):
    name_of_ref_class: NameOfClassVehicleJourneyRefStructureType = field(
        default=NameOfClassVehicleJourneyRefStructureType.VEHICLE_JOURNEY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
