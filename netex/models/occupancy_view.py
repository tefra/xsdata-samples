from __future__ import annotations

from dataclasses import dataclass

from .occupancy_view_version_structure import OccupancyViewVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OccupancyView(OccupancyViewVersionStructure):
    """
    A simple VIEW of OCCUPANCY as a first implementation without full
    support of DECK PLAN.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
