from __future__ import annotations

from dataclasses import dataclass

from .traffic_control_point_ref_structure import (
    TrafficControlPointRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrafficControlPointRef(TrafficControlPointRefStructure):
    """
    Reference to a TRAFFIC CONTROL POINT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
