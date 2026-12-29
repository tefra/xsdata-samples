from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_position_alignment_ref_structure_type import (
    NameOfClassVehiclePositionAlignmentRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePositionAlignmentRefStructure(VersionOfObjectRefStructure):
    """
    Type for reference to a VEHICLE POSITION ALIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehiclePositionAlignmentRefStructure
    """

    name_of_ref_class: NameOfClassVehiclePositionAlignmentRefStructureType = field(
        default=NameOfClassVehiclePositionAlignmentRefStructureType.VEHICLE_POSITION_ALIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
