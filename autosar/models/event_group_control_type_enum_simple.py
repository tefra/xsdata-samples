from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class EventGroupControlTypeEnumSimple(StrEnum):
    """
    :cvar ACTIVATION_AND_TRIGGER_UNICAST: Activate the data path for
        unicast events and triggered unicast events that are sent out
        after a client got subscribed.
    :cvar ACTIVATION_MULTICAST: Activate the data path for multicast
        events of an EventGroup.
    :cvar ACTIVATION_UNICAST: Activate the data path for unicast events
        of an EventGroup.
    :cvar ACTIVATION_UNICAST_AND_MULTICAST: Activate the data path for
        unicast and multicast events of an EventGroup if they use the
        identical data path.
    :cvar TRIGGER_UNICAST: Activate the data path for triggered unicast
        events that are sent out after a client got subscribed.
    """

    ACTIVATION_AND_TRIGGER_UNICAST = "ACTIVATION-AND-TRIGGER-UNICAST"
    ACTIVATION_MULTICAST = "ACTIVATION-MULTICAST"
    ACTIVATION_UNICAST = "ACTIVATION-UNICAST"
    ACTIVATION_UNICAST_AND_MULTICAST = "ACTIVATION-UNICAST-AND-MULTICAST"
    TRIGGER_UNICAST = "TRIGGER-UNICAST"
