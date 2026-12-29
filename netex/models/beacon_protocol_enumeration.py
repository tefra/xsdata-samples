from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class BeaconProtocolEnumeration(StrEnum):
    """
    Allowed values for beacon protocols.

    Attributes:
        I_BEACON: Apple beacon protocol
        EDDYSTONE: Android beacons
        VDV431: Usage of VDV 431
    """

    I_BEACON = "iBeacon"
    EDDYSTONE = "Eddystone"
    VDV431 = "VDV431"
