from __future__ import annotations

from dataclasses import dataclass

from .timing_point_version_structure import TimingPointVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ReliefPointDummy(TimingPointVersionStructure):
    """
    A TIMING POINT where a relief is possible, i.e. a driver may take on or
    hand over a vehicle.

    The vehicle may sometimes be left unattended.
    """

    class Meta:
        name = "ReliefPoint_Dummy"
        namespace = "http://www.netex.org.uk/netex"
