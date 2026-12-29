from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class BeaconDirectionEnumeration(StrEnum):
    """
    Allowed values for communication direction of beacon.

    Attributes:
        UNIDIRECTIONAL: Normal unidirectional beacon. Usually a backend
            is then mandatory.
        BIDIRECTIONAL: The beacon is able to do bidirectional
            transmissions.
    """

    UNIDIRECTIONAL = "unidirectional"
    BIDIRECTIONAL = "bidirectional"
