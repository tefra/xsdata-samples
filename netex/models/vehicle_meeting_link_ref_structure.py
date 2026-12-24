from __future__ import annotations

from dataclasses import dataclass, field

from .link_ref_structure import LinkRefStructure
from .name_of_class_vehicle_meeting_link_ref_structure_type import (
    NameOfClassVehicleMeetingLinkRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleMeetingLinkRefStructure(LinkRefStructure):
    name_of_ref_class: NameOfClassVehicleMeetingLinkRefStructureType = field(
        default=NameOfClassVehicleMeetingLinkRefStructureType.VEHICLE_MEETING_LINK,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
