from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeSpecialNavigationStationBaseTypeValue(StrEnum):
    MASTER = "MASTER"
    SLAVE = "SLAVE"
    RED_SLAVE = "RED_SLAVE"
    GREEN_SLAVE = "GREEN_SLAVE"
    PURPLE_SLAVE = "PURPLE_SLAVE"
