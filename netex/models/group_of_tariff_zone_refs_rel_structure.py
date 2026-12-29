from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .group_of_tariff_zones_ref import GroupOfTariffZonesRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfTariffZoneRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of GROUP OF TARIFF ZONEs.
    """

    class Meta:
        name = "groupOfTariffZoneRefs_RelStructure"

    group_of_tariff_zones_ref: Sequence[GroupOfTariffZonesRef] = field(
        default_factory=list,
        metadata={
            "name": "GroupOfTariffZonesRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
