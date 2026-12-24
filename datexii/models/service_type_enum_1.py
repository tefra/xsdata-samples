from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


class ServiceTypeEnum1(StrEnum):
    FULL_SERVICE = "fullService"
    SELF_SERVICE = "selfService"
    UNATTENDED = "unattended"
    EXTENDED = "_extended"
