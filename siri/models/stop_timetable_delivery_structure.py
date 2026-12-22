from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_delivery_structure import (
    AbstractServiceDeliveryStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.timetabled_stop_visit_cancellation_structure import (
    TimetabledStopVisitCancellationStructure,
)
from siri.models.timetabled_stop_visit_structure import (
    TimetabledStopVisitStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopTimetableDeliveryStructure(AbstractServiceDeliveryStructure):
    """
    Data type Delivery for Stop Timetable Service.

    :ivar timetabled_stop_visit: A visit to a stop by a VEHICLE as an
        arrival and /or departure, as timetabled in the production
        timetable.
    :ivar timetabled_stop_visit_cancellation: A cancellation of a
        previously issued TimetabledStopVisit.
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    timetabled_stop_visit: list[TimetabledStopVisitStructure] = field(
        default_factory=list,
        metadata={
            "name": "TimetabledStopVisit",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    timetabled_stop_visit_cancellation: list[
        TimetabledStopVisitCancellationStructure
    ] = field(
        default_factory=list,
        metadata={
            "name": "TimetabledStopVisitCancellation",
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
