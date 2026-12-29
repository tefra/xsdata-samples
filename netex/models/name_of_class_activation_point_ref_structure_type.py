from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassActivationPointRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ActivationPoint.
    """

    ACTIVATION_POINT = "ActivationPoint"
    BEACON_POINT = "BeaconPoint"
