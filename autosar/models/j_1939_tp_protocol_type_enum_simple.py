from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class J1939TpProtocolTypeEnumSimple(StrEnum):
    """
    :cvar BAM: Use BAM protocol variant of J1939-21 exclusively.
    :cvar BAMCMDT: Use BAM or CMDT, depending on Meta Data for the
        destination address.
    :cvar CMDT: Use CMDT protocol variant of J1939-21 (aka RTS/CTS)
        exclusively.
    :cvar ETP: Use ETP protocol of ISO 11783-6.
    :cvar FDBAM: Use FD BAM protocol variant of J1939-22 exclusively.
    :cvar FDBAMCMDT: Use FD BAM or FD CMDT, depending on Meta Data for
        the destination address.
    :cvar FDCMDT: Use FD CMDT protocol variant of J1939-22 (aka FD
        RTS/CTS) exclusively.
    :cvar FPP: Use fast packet protocol of NMEA 2000.
    """

    BAM = "BAM"
    BAMCMDT = "BAMCMDT"
    CMDT = "CMDT"
    ETP = "ETP"
    FDBAM = "FDBAM"
    FDBAMCMDT = "FDBAMCMDT"
    FDCMDT = "FDCMDT"
    FPP = "FPP"
