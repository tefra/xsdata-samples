from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class InstanceOfDayEnum1(StrEnum):
    FIRST_INSTANCE = "firstInstance"
    SECOND_INSTANCE = "secondInstance"
    THIRD_INSTANCE = "thirdInstance"
    FOURTH_INSTANCE = "fourthInstance"
    FIFTH_INSTANCE = "fifthInstance"
    LAST_INSTANCE = "lastInstance"
    EXTENDED = "_extended"
