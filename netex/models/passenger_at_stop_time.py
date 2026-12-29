from __future__ import annotations

from dataclasses import dataclass

from .passenger_at_stop_time_versioned_child_structure import (
    PassengerAtStopTimeVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerAtStopTime(PassengerAtStopTimeVersionedChildStructure):
    """
    Time at which a passenger should be at a stop to commence or finish a
    process. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
