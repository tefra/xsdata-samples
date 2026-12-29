from __future__ import annotations

from dataclasses import dataclass

from .site_version_structure import SiteVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StopPlaceDummy(SiteVersionStructure):
    """
    Dummy Type to get round SG limitations.

    Can be a STOP PLACE, VEHICLE MEETING POINT, TAXI RANK.
    """

    class Meta:
        name = "StopPlace_Dummy"
        namespace = "http://www.netex.org.uk/netex"
