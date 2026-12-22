from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_delivery_structure import (
    AbstractServiceDeliveryStructure,
)
from siri.models.estimated_version_frame_structure import (
    EstimatedVersionFrameStructure,
)
from siri.models.extensions_1 import Extensions1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedTimetableDeliveryStructure(AbstractServiceDeliveryStructure):
    """
    Type for Delivery for Real-time Timetable Service.

    :ivar estimated_journey_version_frame: Estimated Journeys of a
        common TIMETABLE VERSION FRAME, grouped by timetable version.
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    estimated_journey_version_frame: list[EstimatedVersionFrameStructure] = (
        field(
            default_factory=list,
            metadata={
                "name": "EstimatedJourneyVersionFrame",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )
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
