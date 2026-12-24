from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class DriverCharacteristicsTypeEnum1(StrEnum):
    DISABLED_WITH_PERMIT = "disabledWithPermit"
    HOTEL_GUEST = "hotelGuest"
    LEARNER_DRIVER = "learnerDriver"
    LOCAL_RESIDENT = "localResident"
    EXTENDED = "_extended"
