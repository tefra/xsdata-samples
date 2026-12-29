from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class BeaconTypeEnumeration(StrEnum):
    """
    Allowed values for Beacon Type.

    Attributes:
        BLE: bluetooth low energy
        UWB: ultra wide band
        WIFI: In some cases the beacon is a wifi hot spot.
    """

    BLE = "ble"
    UWB = "uwb"
    WIFI = "wifi"
