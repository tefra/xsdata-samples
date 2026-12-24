from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class ViolatedSafetyConditionBehaviorEnumSimple(StrEnum):
    """
    :cvar CANCEL_CAMPAIGN: This enumerator supports the ability to
        cancel the update campaign in response to a violated safety
        condition.
    :cvar WAIT_FOR_VEHICLE_SAFE_STATE: This enumerator supports the
        ability to wait for the vehicle to acquire a safe state in
        response to a violated safety condition.
    """

    CANCEL_CAMPAIGN = "CANCEL-CAMPAIGN"
    WAIT_FOR_VEHICLE_SAFE_STATE = "WAIT-FOR-VEHICLE-SAFE-STATE"
