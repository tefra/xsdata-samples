from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class StateManagementStateRequestSubtypesEnum(StrEnum):
    STATE_MANAGEMENT_REQUEST_ERROR = "STATE-MANAGEMENT-REQUEST-ERROR"
    STATE_MANAGEMENT_REQUEST_TRIGGER = "STATE-MANAGEMENT-REQUEST-TRIGGER"
    STATE_MANAGEMENT_STATE_REQUEST = "STATE-MANAGEMENT-STATE-REQUEST"
