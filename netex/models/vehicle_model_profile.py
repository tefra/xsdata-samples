from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_model_profile_version_structure import (
    VehicleModelProfileVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleModelProfile(VehicleModelProfileVersionStructure):
    """
    A set of characteristics of equipment installed on-board and
    characterising a VEHICLE MODEL PROFILE. +v1.2.2.

    Attributes:
        id: Identifier of MODEL PROFILE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
