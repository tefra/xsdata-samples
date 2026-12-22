from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


class CongestionEnumeration(StrEnum):
    """
    Allowed values for a CHECK CONSTRAINT.
    """

    NO_WAITING = "noWaiting"
    QUEUE = "queue"
    CROWDING = "crowding"
    FULL = "full"
