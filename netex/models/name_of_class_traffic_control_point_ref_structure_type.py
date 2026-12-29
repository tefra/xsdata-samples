from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTrafficControlPointRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TrafficControlPoint.
    """

    POINT = "Point"
    TRAFFIC_CONTROL_POINT = "TrafficControlPoint"
