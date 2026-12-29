from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_quay_alignment_ref_structure_type import (
    NameOfClassVehicleQuayAlignmentRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleQuayAlignmentRefStructure(VersionOfObjectRefStructure):
    """
    Type for reference to a VEHICLE QUAY ALIGNMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleQuayAlignmentRefStructure
    """

    name_of_ref_class: NameOfClassVehicleQuayAlignmentRefStructureType = field(
        default=NameOfClassVehicleQuayAlignmentRefStructureType.VEHICLE_QUAY_ALIGNMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
