from __future__ import annotations

from dataclasses import dataclass

from .zone_version_structure import ZoneVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TariffZoneDummy(ZoneVersionStructure):
    """
    Dummy TARIFF ZONE to workaround xML spy Substitution Group limitations.
    """

    class Meta:
        name = "TariffZone_Dummy"
        namespace = "http://www.netex.org.uk/netex"
