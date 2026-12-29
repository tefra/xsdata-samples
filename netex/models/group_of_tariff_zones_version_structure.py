from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_version_structure import (
    GroupOfEntitiesVersionStructure,
)
from .tariff_zone_refs_rel_structure import TariffZoneRefsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfTariffZonesVersionStructure(GroupOfEntitiesVersionStructure):
    """
    Type for GROUP OF TARIFF ZONEs.

    Attributes:
        members: TARIFF ZONEs in GROUP OF TARIFF ZONEs.
    """

    class Meta:
        name = "GroupOfTariffZones_VersionStructure"

    members: TariffZoneRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
