from __future__ import annotations

from dataclasses import dataclass, field

from .recharging_bay_version_structure import RechargingBayVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingBay(RechargingBayVersionStructure):
    """
    A PARKING BAY specifically equipped for recharging VEHICLEs. +v2.0.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
