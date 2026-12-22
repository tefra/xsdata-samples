from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.stop_point_ref_structure import StopPointRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DatedVehicleJourneyIndirectRefStructure:
    """
    Type for Origin and Destination stop of a VEHICLE JOURNEY.

    :ivar origin_ref: The origin is used to help identify the VEHICLE
        JOURNEY.
    :ivar aimed_departure_time: Departure time from origin SCHEDULED
        STOP POINT.
    :ivar destination_ref: The destination is used to help identify the
        VEHICLE JOURNEY.
    :ivar aimed_arrival_time: Arrival time at destination SCHEDULED STOP
        POINT.
    """

    origin_ref: StopPointRefStructure = field(
        metadata={
            "name": "OriginRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    aimed_departure_time: XmlDateTime = field(
        metadata={
            "name": "AimedDepartureTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    destination_ref: StopPointRefStructure = field(
        metadata={
            "name": "DestinationRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    aimed_arrival_time: XmlDateTime = field(
        metadata={
            "name": "AimedArrivalTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
