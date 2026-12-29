from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class MeetingUsageEnumeration(StrEnum):
    """
    Allowed values for meeting usage of VEHICLE MEETING POINTs. +v1.2.2.
    """

    PICK_UP = "pickUp"
    SET_DOWN = "setDown"
    ALL = "all"
