from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_tariff_zone_ref_structure_type import (
    NameOfClassTariffZoneRefStructureType,
)
from .zone_ref_structure import ZoneRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TariffZoneRefStructure(ZoneRefStructure):
    """
    Type for a reference to a TARIFF ZONE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TariffZoneRefStructure
    """

    name_of_ref_class: NameOfClassTariffZoneRefStructureType = field(
        default=NameOfClassTariffZoneRefStructureType.TARIFF_ZONE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
