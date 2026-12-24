from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class VerificationStatusIndicationModeEnumSimple(StrEnum):
    """
    :cvar FAILURE_AND_SUCCESS: Verification attempts that came out
        "false" or "true" shall be forwarded to the application
        software.
    :cvar FAILURE_ONLY: Only verification attempts that came out "false"
        shall be forwarded to the application software.
    """

    FAILURE_AND_SUCCESS = "FAILURE-AND-SUCCESS"
    FAILURE_ONLY = "FAILURE-ONLY"
