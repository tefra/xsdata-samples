from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


class EnergyInfrastructureSiteTypeEnum1(StrEnum):
    ROOFED_STATION = "roofedStation"
    IN_BUILDING = "inBuilding"
    OPEN_SPACE = "openSpace"
    ONSTREET = "onstreet"
    ON_COMPANY_SITE = "onCompanySite"
    OTHER = "other"
    EXTENDED = "_extended"
