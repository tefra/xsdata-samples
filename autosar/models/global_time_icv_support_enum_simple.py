from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class GlobalTimeIcvSupportEnumSimple(StrEnum):
    """
    :cvar ICV_NOT_SUPPORTED: The ICV is not supported
    :cvar ICV_SUPPORTED: The ICV is supported
    """

    ICV_NOT_SUPPORTED = "ICV-NOT-SUPPORTED"
    ICV_SUPPORTED = "ICV-SUPPORTED"
