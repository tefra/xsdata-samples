from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class EthernetCouplingPortPreemptionEnumSimple(StrEnum):
    """
    :cvar EXPRESS: Frames assigned to the traffic class associated with
        this CouplingPortFifo will never be preempted.
    :cvar PREEMPTABLE: Frames assigned to the traffic class associated
        with this CouplingPortFifo may be preempted.
    """

    EXPRESS = "EXPRESS"
    PREEMPTABLE = "PREEMPTABLE"
