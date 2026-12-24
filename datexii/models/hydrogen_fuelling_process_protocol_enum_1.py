from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


class HydrogenFuellingProcessProtocolEnum1(StrEnum):
    SAE2601V2010 = "sae2601v2010"
    SAE2601V2014 = "sae2601v2014"
    SAE2601V2016 = "sae2601v2016"
    MC_METHOD = "mcMethod"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
