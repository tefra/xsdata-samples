from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_facility_requirement_ref_structure_type import (
    NameOfClassFacilityRequirementRefStructureType,
)
from .vehicle_requirement_ref_structure import VehicleRequirementRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FacilityRequirementRefStructure(VehicleRequirementRefStructure):
    name_of_ref_class: NameOfClassFacilityRequirementRefStructureType = field(
        default=NameOfClassFacilityRequirementRefStructureType.FACILITY_REQUIREMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
