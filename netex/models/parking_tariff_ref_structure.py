from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_parking_tariff_ref_structure_type import (
    NameOfClassParkingTariffRefStructureType,
)
from .tariff_ref_structure import TariffRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingTariffRefStructure(TariffRefStructure):
    """
    Type for a reference to a PARKING TARIFF.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ParkingTariffRefStructure
    """

    name_of_ref_class: NameOfClassParkingTariffRefStructureType = field(
        default=NameOfClassParkingTariffRefStructureType.PARKING_TARIFF,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
