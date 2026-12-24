from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class HydrogenFuellingProcessProtocolEnum2(StrEnum):
    SAEJ2601V2010 = "saej2601v2010"
    SAEJ2601V2014 = "saej2601v2014"
    SAEJ2601V2016 = "saej2601v2016"
    MC_METHOD = "mcMethod"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
