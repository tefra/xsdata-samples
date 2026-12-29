from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_fare_zone_ref_structure_type import (
    NameOfClassFareZoneRefStructureType,
)
from .tariff_zone_ref_structure import TariffZoneRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareZoneRefStructure(TariffZoneRefStructure):
    """
    Type for Reference to a FARE ZONE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FareZoneRefStructure
    """

    name_of_ref_class: NameOfClassFareZoneRefStructureType = field(
        default=NameOfClassFareZoneRefStructureType.FARE_ZONE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
