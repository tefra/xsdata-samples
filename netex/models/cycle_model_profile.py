from __future__ import annotations

from dataclasses import dataclass, field

from .cycle_model_profile_version_structure import (
    CycleModelProfileVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CycleModelProfile(CycleModelProfileVersionStructure):
    """
    A set of characteristics of equipment installed on-board and
    characterising a CYCLE MODEL PROFILE. +v1.2.2.

    Attributes:
        id: Identifier of CYCLE MODEL PROFILE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
