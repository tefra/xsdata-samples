from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.abstract_feeder_item_structure import (
    AbstractFeederItemStructure,
)
from siri.models.aimed_arrival_time import AimedArrivalTime
from siri.models.arrival_platform_name import ArrivalPlatformName
from siri.models.clear_down_ref_structure import ClearDownRefStructure
from siri.models.extensions_1 import Extensions1
from siri.models.interchange_journey_structure import (
    InterchangeJourneyStructure,
)
from siri.models.vehicle_at_stop import VehicleAtStop

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class MonitoredFeederArrivalStructure(AbstractFeederItemStructure):
    """
    Type for Real time connection at a stop.

    :ivar clear_down_ref: Direct Cleardown identifier of connection
        arrival Activity that is being deleted.
    :ivar feeder_journey: Information about the feeder journey.
    :ivar vehicle_at_stop:
    :ivar number_of_transfer_passengers: Number of passengers who wish
        to transfer at the connection. If absent, not known.
    :ivar aimed_arrival_time:
    :ivar expected_arrival_time: Predicted arrival time at the
        connection zone.
    :ivar arrival_platform_name:
    :ivar suggested_wait_decision_time: Latest time by which the feeder
        needs informationabout the connection from the distributor as to
        whether it will wait and for how long. (since SIRI 2.0)
    :ivar extensions:
    """

    clear_down_ref: ClearDownRefStructure | None = field(
        default=None,
        metadata={
            "name": "ClearDownRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    feeder_journey: InterchangeJourneyStructure = field(
        metadata={
            "name": "FeederJourney",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    vehicle_at_stop: VehicleAtStop | None = field(
        default=None,
        metadata={
            "name": "VehicleAtStop",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    number_of_transfer_passengers: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfTransferPassengers",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_arrival_time: AimedArrivalTime | None = field(
        default=None,
        metadata={
            "name": "AimedArrivalTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    expected_arrival_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "ExpectedArrivalTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    arrival_platform_name: ArrivalPlatformName | None = field(
        default=None,
        metadata={
            "name": "ArrivalPlatformName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    suggested_wait_decision_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "SuggestedWaitDecisionTime",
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
