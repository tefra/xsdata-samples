from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.visit_number import VisitNumber

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectingJourneyFilterStructure:
    """
    Type for filter for connecting journeys.

    :ivar dated_vehicle_journey_ref: A reference to a dated VEHICLE
        JOURNEY.
    :ivar visit_number:
    :ivar timetabled_arrival_time: Timetabled arrival time at the
        connection point.
    """

    dated_vehicle_journey_ref: str = field(
        metadata={
            "name": "DatedVehicleJourneyRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    visit_number: VisitNumber | None = field(
        default=None,
        metadata={
            "name": "VisitNumber",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    timetabled_arrival_time: XmlDateTime = field(
        metadata={
            "name": "TimetabledArrivalTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
