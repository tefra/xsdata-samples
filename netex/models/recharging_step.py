from __future__ import annotations

from dataclasses import dataclass, field

from .recharging_step_version_structure import RechargingStepVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingStep(RechargingStepVersionStructure):
    """
    The planned charging of a VEHICLE at a PARKING POINT on a specific
    VEHICLE JOURNEY. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
