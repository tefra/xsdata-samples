from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_equipment_profile_member_version_structure import (
    VehicleEquipmentProfileMemberVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleEquipmentProfileMember(
    VehicleEquipmentProfileMemberVersionStructure
):
    """
    A element within a VEHICLE EQUIPMENT PROFILE specifying the number of
    units of a given a TYPE OF EQUIPMENT.

    Attributes:
        id: Identifier of VEHICLE EQUIPMENT PROFILE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
