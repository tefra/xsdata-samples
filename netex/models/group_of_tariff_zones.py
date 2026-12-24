from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_tariff_zones_version_structure import (
    GroupOfTariffZonesVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfTariffZones(GroupOfTariffZonesVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
