from __future__ import annotations

from dataclasses import dataclass, field

from .journey_timing_ref_structure import JourneyTimingRefStructure
from .name_of_class_vehicle_type_preference_ref_structure_type import (
    NameOfClassVehicleTypePreferenceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleTypePreferenceRefStructure(JourneyTimingRefStructure):
    """
    Type for a reference to a VEHICLE TYPE PREFERENCE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleTypePreferenceRefStructure
    """

    name_of_ref_class: NameOfClassVehicleTypePreferenceRefStructureType = field(
        default=NameOfClassVehicleTypePreferenceRefStructureType.VEHICLE_TYPE_PREFERENCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
