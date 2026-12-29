from __future__ import annotations

from dataclasses import dataclass, field

from .car_model_profile_version_structure import (
    CarModelProfileVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CarModelProfile(CarModelProfileVersionStructure):
    """
    A set of characteristics of equipment installed on-board and
    characterising a CAR MODEL PROFILE. +v1.2.2.

    Attributes:
        id: Identifier of CAR MODEL PROFILE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
