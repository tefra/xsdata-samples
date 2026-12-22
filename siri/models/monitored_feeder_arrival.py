from __future__ import annotations

from dataclasses import dataclass

from siri.models.monitored_feeder_arrival_structure import (
    MonitoredFeederArrivalStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class MonitoredFeederArrival(MonitoredFeederArrivalStructure):
    """
    A feeder arrival at the connection point.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
