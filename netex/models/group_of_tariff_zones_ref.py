from __future__ import annotations

from dataclasses import dataclass

from .group_of_tariff_zones_ref_structure import GroupOfTariffZonesRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfTariffZonesRef(GroupOfTariffZonesRefStructure):
    """
    Reference to a GROUP OF TARIFF ZONEs.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
