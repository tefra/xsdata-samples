from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .vehicle_requirement_version_structure import (
    VehicleRequirementVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleManoeuvringRequirementVersionStructure(
    VehicleRequirementVersionStructure
):
    """
    Type for a VEHICLE Manoeuvring REQUIREMENT.

    Attributes:
        reversible: Whether vehicle must be reversible.
        minimum_turning_circle: Minimum distance needed to turn vehicle.
        minimum_overtaking_width: Minimum distance needed to overtake.
        minimum_length: Minimum distance needed to accommodate vehicle.
    """

    class Meta:
        name = "VehicleManoeuvringRequirement_VersionStructure"

    reversible: bool | None = field(
        default=None,
        metadata={
            "name": "Reversible",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    minimum_turning_circle: Decimal | None = field(
        default=None,
        metadata={
            "name": "MinimumTurningCircle",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_overtaking_width: Decimal | None = field(
        default=None,
        metadata={
            "name": "MinimumOvertakingWidth",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_length: Decimal | None = field(
        default=None,
        metadata={
            "name": "MinimumLength",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
