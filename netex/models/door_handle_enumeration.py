from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DoorHandleEnumeration(StrEnum):
    """
    Allowed values for the type of handle for a door.

    Attributes:
        NONE:
        LEVER: Lever handle
        BUTTON:
        KNOB:
        CRASH_BAR: Panic bar
        DOOR_HANDLE: Door handle
        GRAB_RAIL: Grab rail or grab handle
        WINDOW_LEVER: Window lever
        VERTICAL: Marshal's baton, vertical bar
        OTHER:
    """

    NONE = "none"
    LEVER = "lever"
    BUTTON = "button"
    KNOB = "knob"
    CRASH_BAR = "crashBar"
    DOOR_HANDLE = "doorHandle"
    GRAB_RAIL = "grabRail"
    WINDOW_LEVER = "windowLever"
    VERTICAL = "vertical"
    OTHER = "other"
