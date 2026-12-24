from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class RemotingTechnologyEnumSimple(StrEnum):
    """
    :cvar AR_CLIENT_SERVER: AUTOSAR Client Server is used as remote
        technology.
    :cvar SOMEIP: SOME/IP is used as remote technology.
    """

    AR_CLIENT_SERVER = "AR--CLIENT--SERVER"
    SOMEIP = "SOMEIP"
