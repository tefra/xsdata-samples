from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTariffZoneRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TariffZone.
    """

    FARE_ZONE = "FareZone"
    TARIFF_ZONE = "TariffZone"
