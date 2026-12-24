from __future__ import annotations

from dataclasses import dataclass

from .site_version_structure import SiteVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StopPlaceDummy(SiteVersionStructure):
    class Meta:
        name = "StopPlace_Dummy"
        namespace = "http://www.netex.org.uk/netex"
