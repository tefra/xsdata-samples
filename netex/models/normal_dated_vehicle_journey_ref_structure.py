from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_journey_ref_structure_type import (
    NameOfClassVehicleJourneyRefStructureType,
)
from .vehicle_journey_ref_structure import VehicleJourneyRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class NormalDatedVehicleJourneyRefStructure(VehicleJourneyRefStructure):
    name_of_ref_class: NameOfClassVehicleJourneyRefStructureType = field(
        default=NameOfClassVehicleJourneyRefStructureType.NORMAL_DATED_VEHICLE_JOURNEY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
