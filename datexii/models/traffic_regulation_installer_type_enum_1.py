from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class TrafficRegulationInstallerTypeEnum1(StrEnum):
    FIRE_BRIGADE = "fireBrigade"
    POLICE = "police"
    PUBLIC_WORK_OR_UTILITY_COMPANIES = "publicWorkOrUtilityCompanies"
    ROAD_OPERATOR = "roadOperator"
    EXTENDED = "_extended"
