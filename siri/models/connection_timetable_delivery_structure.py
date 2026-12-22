from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_delivery_structure import (
    AbstractServiceDeliveryStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.timetabled_feeder_arrival import TimetabledFeederArrival
from siri.models.timetabled_feeder_arrival_cancellation import (
    TimetabledFeederArrivalCancellation,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionTimetableDeliveryStructure(AbstractServiceDeliveryStructure):
    """
    Type for Delivery for Connection Protection.

    :ivar timetabled_feeder_arrival:
    :ivar timetabled_feeder_arrival_cancellation:
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    timetabled_feeder_arrival: list[TimetabledFeederArrival] = field(
        default_factory=list,
        metadata={
            "name": "TimetabledFeederArrival",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    timetabled_feeder_arrival_cancellation: list[
        TimetabledFeederArrivalCancellation
    ] = field(
        default_factory=list,
        metadata={
            "name": "TimetabledFeederArrivalCancellation",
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
