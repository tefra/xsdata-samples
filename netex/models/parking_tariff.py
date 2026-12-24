from __future__ import annotations

from dataclasses import dataclass, field

from .parking_tariff_version_structure import ParkingTariffVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingTariff(ParkingTariffVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
