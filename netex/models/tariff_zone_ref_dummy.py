from __future__ import annotations

from dataclasses import dataclass

from .zone_ref_structure import ZoneRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TariffZoneRefDummy(ZoneRefStructure):
    class Meta:
        name = "TariffZoneRef_Dummy"
        namespace = "http://www.netex.org.uk/netex"
