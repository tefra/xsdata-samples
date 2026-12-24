from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class SwitchMacAddressLearningEnumSimple(StrEnum):
    """
    :cvar INDEPENDENT_VLAN_LEARNING: Defines the Independent Vlan
        Learning (IVL) mode.
    :cvar SHARED_VLAN_LEARNING: Defines the Shared Vlan Learning (SVL)
        mode.
    """

    INDEPENDENT_VLAN_LEARNING = "INDEPENDENT-VLAN-LEARNING"
    SHARED_VLAN_LEARNING = "SHARED-VLAN-LEARNING"
