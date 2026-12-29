from __future__ import annotations

from dataclasses import dataclass

from .recharging_point_assignment_version_structure import (
    RechargingPointAssignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingPointAssignment(RechargingPointAssignmentVersionStructure):
    """
    The allocation of a TIMING POINT to a SITE COMPONENT such as a PARKING
    BAY that has VEHICLE CHARGING EQUIPMENT. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
