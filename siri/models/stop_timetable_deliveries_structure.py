from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.stop_timetable_delivery import StopTimetableDelivery

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopTimetableDeliveriesStructure:
    """
    Type for stop timetable deliveries.

    Used in WSDL.
    """

    stop_timetable_delivery: StopTimetableDelivery = field(
        metadata={
            "name": "StopTimetableDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
