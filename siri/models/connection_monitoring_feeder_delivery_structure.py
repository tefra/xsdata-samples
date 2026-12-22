from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_delivery_structure import (
    AbstractServiceDeliveryStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.monitored_feeder_arrival import MonitoredFeederArrival
from siri.models.monitored_feeder_arrival_cancellation import (
    MonitoredFeederArrivalCancellation,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionMonitoringFeederDeliveryStructure(
    AbstractServiceDeliveryStructure
):
    """
    Type for Delivery for Connection Monitoring.

    :ivar monitored_feeder_arrival:
    :ivar monitored_feeder_arrival_cancellation:
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    monitored_feeder_arrival: list[MonitoredFeederArrival] = field(
        default_factory=list,
        metadata={
            "name": "MonitoredFeederArrival",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    monitored_feeder_arrival_cancellation: list[
        MonitoredFeederArrivalCancellation
    ] = field(
        default_factory=list,
        metadata={
            "name": "MonitoredFeederArrivalCancellation",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )
