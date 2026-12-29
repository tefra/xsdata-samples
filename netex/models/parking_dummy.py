from __future__ import annotations

from dataclasses import dataclass

from .site_version_structure import SiteVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingDummy(SiteVersionStructure):
    """
    Dummy Type to get round SG limitations.
    """

    class Meta:
        name = "Parking_Dummy"
        namespace = "http://www.netex.org.uk/netex"
