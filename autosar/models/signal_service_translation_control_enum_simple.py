from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class SignalServiceTranslationControlEnumSimple(StrEnum):
    """
    :cvar ALL_PARTIAL_NETWORKS_ACTIVE: Defines the start of service
        control when all specified partial networks are active.
    :cvar ANY_PARTIAL_NETWORK_ACTIVE: Defines the start of service
        control when any specified partial network is active.
    :cvar PARTIAL_NETWORK: Defines the start of service control when
        specific partial networks are active.
    :cvar SERVICE_DISCOVERY: Defines the start of service control when
        other service is available.
    :cvar TRANSLATION_START: Defines the start of service control at
        translation start.
    """

    ALL_PARTIAL_NETWORKS_ACTIVE = "ALL-PARTIAL-NETWORKS-ACTIVE"
    ANY_PARTIAL_NETWORK_ACTIVE = "ANY-PARTIAL-NETWORK-ACTIVE"
    PARTIAL_NETWORK = "PARTIAL-NETWORK"
    SERVICE_DISCOVERY = "SERVICE-DISCOVERY"
    TRANSLATION_START = "TRANSLATION-START"
