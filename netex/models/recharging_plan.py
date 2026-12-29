from __future__ import annotations

from dataclasses import dataclass, field

from .recharging_plan_version_structure import RechargingPlanVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingPlan(RechargingPlanVersionStructure):
    """
    A plan for periodically charging a VEHICLE while executing a BLOCK or
    BLOCKs. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
