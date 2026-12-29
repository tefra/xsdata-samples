from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_group_of_tariff_zones_ref_structure_type import (
    NameOfClassGroupOfTariffZonesRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfTariffZonesRefStructure(GroupOfEntitiesRefStructure):
    """
    Type for a GROUP OF TARIFF ZONEs.

    Attributes:
        name_of_ref_class: Automatic reference class for
            GroupOfTariffZonesRefStructure
    """

    name_of_ref_class: NameOfClassGroupOfTariffZonesRefStructureType = field(
        default=NameOfClassGroupOfTariffZonesRefStructureType.GROUP_OF_TARIFF_ZONES,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
