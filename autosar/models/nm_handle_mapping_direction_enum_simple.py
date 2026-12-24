from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class NmHandleMappingDirectionEnumSimple(StrEnum):
    """
    :cvar FUNCTION_GROUP_STATE_TO_NM_HANDLE: The purpose of the mapping
        is to indicate which function group state requires network
        access.
    :cvar NM_HANDLE_ACTIVE_TO_FUNCTION_GROUP_STATE: The purpose of the
        mapping is to indicate that the function group shall be switched
        to a given state if the network handle becomes active.
    :cvar NM_HANDLE_INACTIVE_TO_FUNCTION_GROUP_STATE: The purpose of the
        mapping is to indicate that the function group shall be switched
        to a given state if the network handle becomes inactive.
    """

    FUNCTION_GROUP_STATE_TO_NM_HANDLE = "FUNCTION-GROUP-STATE-TO-NM-HANDLE"
    NM_HANDLE_ACTIVE_TO_FUNCTION_GROUP_STATE = (
        "NM-HANDLE-ACTIVE-TO-FUNCTION-GROUP-STATE"
    )
    NM_HANDLE_INACTIVE_TO_FUNCTION_GROUP_STATE = (
        "NM-HANDLE-INACTIVE-TO-FUNCTION-GROUP-STATE"
    )
