from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class J1939NmAddressConfigurationCapabilityEnumSimple(StrEnum):
    """
    :cvar J_1939_NM_AAC: Arbitrary Address Capable CA
    :cvar J_1939_NM_CCA: Command Configurable Address CA.
    :cvar J_1939_NM_NCA: Non-Configurable Address CA.
    :cvar J_1939_NM_SCA: Self-Configurable Address CA.
    :cvar J_1939_NM_SVCA: Service Configurable Address CA.
    """

    J_1939_NM_AAC = "J-1939-NM--AAC"
    J_1939_NM_CCA = "J-1939-NM--CCA"
    J_1939_NM_NCA = "J-1939-NM--NCA"
    J_1939_NM_SCA = "J-1939-NM--SCA"
    J_1939_NM_SVCA = "J-1939-NM--SVCA"
