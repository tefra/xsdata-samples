from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class DeliveryUnitEnum2(StrEnum):
    LITRE = "litre"
    K_WH = "kWh"
    KG = "kg"
    M3 = "m3"
    IMPERIAL_GALLON = "imperialGallon"
    US_GALLON = "usGallon"
    GAS_GALLON_EQUIVALENT = "gasGallonEquivalent"
    EXTENDED = "_extended"
