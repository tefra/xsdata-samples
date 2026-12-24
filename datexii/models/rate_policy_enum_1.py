from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class RatePolicyEnum1(StrEnum):
    CONTRACT = "contract"
    AD_HOC = "adHoc"
    EXTENDED = "_extended"
