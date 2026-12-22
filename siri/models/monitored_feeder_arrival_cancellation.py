from __future__ import annotations

from dataclasses import dataclass

from siri.models.monitored_feeder_arrival_cancellation_structure import (
    MonitoredFeederArrivalCancellationStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class MonitoredFeederArrivalCancellation(
    MonitoredFeederArrivalCancellationStructure
):
    """
    Cancellation of a feeder arrival at a connection point.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
