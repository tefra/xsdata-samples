from __future__ import annotations

from dataclasses import dataclass

from .site_component_version_structure import SiteComponentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingBayDummy(SiteComponentVersionStructure):
    """
    Dummy Type to get round SG limitations.
    """

    class Meta:
        name = "ParkingBay_Dummy"
        namespace = "http://www.netex.org.uk/netex"
