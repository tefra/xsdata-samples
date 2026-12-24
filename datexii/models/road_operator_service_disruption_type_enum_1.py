from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


class RoadOperatorServiceDisruptionTypeEnum1(StrEnum):
    EMERGENCY_TELEPHONE_NUMBER_OUT_OF_SERVICE = (
        "emergencyTelephoneNumberOutOfService"
    )
    INFORMATION_SERVICE_TELEPHONE_NUMBER_OUT_OF_SERVICE = (
        "informationServiceTelephoneNumberOutOfService"
    )
    NO_TRAFFIC_OFFICER_PATROL_SERVICE = "noTrafficOfficerPatrolService"
    EXTENDED = "_extended"
