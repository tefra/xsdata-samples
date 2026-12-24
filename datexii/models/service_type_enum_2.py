from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class ServiceTypeEnum2(StrEnum):
    FULL_SERVICE = "fullService"
    PHYSICAL_ATTENDANCE = "physicalAttendance"
    SELF_SERVICE = "selfService"
    UNATTENDED = "unattended"
    EXTENDED = "_extended"
