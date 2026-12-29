from __future__ import annotations

from dataclasses import dataclass

from .point_version_structure import PointVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimingPointDummy(PointVersionStructure):
    """
    A POINT against which the timing information necessary to build
    schedules may be recorded.
    """

    class Meta:
        name = "TimingPoint_Dummy"
        namespace = "http://www.netex.org.uk/netex"
