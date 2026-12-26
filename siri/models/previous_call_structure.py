from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_monitored_call_structure import (
    AbstractMonitoredCallStructure,
)
from siri.models.actual_arrival_time import ActualArrivalTime
from siri.models.actual_departure_time import ActualDepartureTime
from siri.models.aimed_arrival_time import AimedArrivalTime
from siri.models.aimed_departure_time import AimedDepartureTime
from siri.models.expected_arrival_time import ExpectedArrivalTime
from siri.models.expected_departure_time import ExpectedDepartureTime
from siri.models.extensions_1 import Extensions1
from siri.models.recorded_departure_capacities import (
    RecordedDepartureCapacities,
)
from siri.models.recorded_departure_occupancy import RecordedDepartureOccupancy
from siri.models.vehicle_at_stop import VehicleAtStop

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PreviousCallStructure(AbstractMonitoredCallStructure):
    """
    Type for CALL at previous stop.
    """

    vehicle_at_stop: VehicleAtStop | None = field(
        default=None,
        metadata={
            "name": "VehicleAtStop",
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
    actual_arrival_time_or_expected_arrival_time: (
        ActualArrivalTime | ExpectedArrivalTime | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ActualArrivalTime",
                    "type": ActualArrivalTime,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ExpectedArrivalTime",
                    "type": ExpectedArrivalTime,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    aimed_departure_time: AimedDepartureTime | None = field(
        default=None,
        metadata={
            "name": "AimedDepartureTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    actual_departure_time_or_expected_departure_time: (
        ActualDepartureTime | ExpectedDepartureTime | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ActualDepartureTime",
                    "type": ActualDepartureTime,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ExpectedDepartureTime",
                    "type": ExpectedDepartureTime,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    recorded_departure_occupancy: list[RecordedDepartureOccupancy] = field(
        default_factory=list,
        metadata={
            "name": "RecordedDepartureOccupancy",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    recorded_departure_capacities: list[RecordedDepartureCapacities] = field(
        default_factory=list,
        metadata={
            "name": "RecordedDepartureCapacities",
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
