from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_parking_charge_band_ref_structure_type import (
    NameOfClassParkingChargeBandRefStructureType,
)
from .time_structure_factor_ref_structure import (
    TimeStructureFactorRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingChargeBandRefStructure(TimeStructureFactorRefStructure):
    """
    Type for a reference to a PARKING TARIFF CHARGE BAND.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ParkingChargeBandRefStructure
    """

    name_of_ref_class: NameOfClassParkingChargeBandRefStructureType = field(
        default=NameOfClassParkingChargeBandRefStructureType.PARKING_CHARGE_BAND,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
