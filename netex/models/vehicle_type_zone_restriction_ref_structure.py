from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_type_zone_restriction_ref_structure_type import (
    NameOfClassVehicleTypeZoneRestrictionRefStructureType,
)
from .zone_ref_structure import ZoneRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleTypeZoneRestrictionRefStructure(ZoneRefStructure):
    """
    Type for Reference to an VEHICLE TYPE ZONE RESTRICTION.

    Left untyped so as to avoid forwards dependency.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleTypeZoneRestrictionRefStructure
    """

    name_of_ref_class: NameOfClassVehicleTypeZoneRestrictionRefStructureType = field(
        default=NameOfClassVehicleTypeZoneRestrictionRefStructureType.VEHICLE_TYPE_ZONE_RESTRICTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
