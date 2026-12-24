from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class GlobalTimeIcvVerificationEnumSimple(StrEnum):
    """
    :cvar ICV_IGNORED: If the ICV is present, then it is ignored
    :cvar ICV_NOT_VERIFIED: The ICV is not supposed to be present. If
        the ICV is present, then the message is ignored.
    :cvar ICV_OPTIONAL: If the ICV is present, then it will be verified.
        If the ICV is not present, then this is also a valid reception
        (no verification required).
    :cvar ICV_VERIFIED: The ICV is required and will be verified.
    """

    ICV_IGNORED = "ICV-IGNORED"
    ICV_NOT_VERIFIED = "ICV-NOT-VERIFIED"
    ICV_OPTIONAL = "ICV-OPTIONAL"
    ICV_VERIFIED = "ICV-VERIFIED"
