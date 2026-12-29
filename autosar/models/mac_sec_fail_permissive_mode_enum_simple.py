from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class MacSecFailPermissiveModeEnumSimple(StrEnum):
    """
    :cvar NEVER: The controlled port will never be set to enabled if the
        participants cannot establish and successfully use a MACsec
        Secure Channel.
    :cvar TIMEOUT: The controlled port will be set to enabled and MACsec
        will not be used in the port if the timeout value
        (onFailPermissiveModeTimeout) is reached and the following
        conditions apply:

        - A participant belonging to the same CA was recognized and
          authenticated.
        - A secure channel could be established.
        - Both participants can transmit and receive MACsec protected
          traffic through the SC.
    """

    NEVER = "NEVER"
    TIMEOUT = "TIMEOUT"
