from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_manoeuvring_requirement_version_structure import (
    VehicleManoeuvringRequirementVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleManoeuvringRequirement(
    VehicleManoeuvringRequirementVersionStructure
):
    """
    Requirements for carrying passengers.

    Attributes:
        id: Identifier of VEHICLE MANOEUVRING REQUIREMENT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
