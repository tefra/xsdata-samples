from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DataTransformationStatusForwardingEnumSimple(StrEnum):
    """
    :cvar NO_TRANSFORMER_STATUS_FORWARDING: The RunnableEntity is not
        able to forward a transformer status code.
    :cvar TRANSFORMER_STATUS_FORWARDING: The RunnableEntity is able to
        forward a transformer status code.
    """

    NO_TRANSFORMER_STATUS_FORWARDING = "NO-TRANSFORMER-STATUS-FORWARDING"
    TRANSFORMER_STATUS_FORWARDING = "TRANSFORMER-STATUS-FORWARDING"
