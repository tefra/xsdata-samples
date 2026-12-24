from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


class ActivationStatusEnum1(StrEnum):
    ACTIVE = "active"
    BEING_SET_UP = "beingSetUp"
    BEING_SHUT_DOWN = "beingShutDown"
    INACTIVE = "inactive"
    SCHEDULED = "scheduled"
    EXTENDED = "_extended"
