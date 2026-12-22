from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_item_structure import AbstractItemStructure
from siri.models.estimated_service_journey_interchange import (
    EstimatedServiceJourneyInterchange,
)
from siri.models.estimated_vehicle_journey import EstimatedVehicleJourney
from siri.models.version_ref import VersionRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedVersionFrameStructure(AbstractItemStructure):
    """
    Type for version frame structure.

    :ivar version_ref:
    :ivar estimated_vehicle_journey:
    :ivar estimated_service_journey_interchange: Connection parameters
        for a monitored SERVICE JOURNEY INTERCHANGE between a feeder and
        distributor journey. SIRI 2.0
    """

    version_ref: VersionRef | None = field(
        default=None,
        metadata={
            "name": "VersionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    estimated_vehicle_journey: list[EstimatedVehicleJourney] = field(
        default_factory=list,
        metadata={
            "name": "EstimatedVehicleJourney",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
    estimated_service_journey_interchange: list[
        EstimatedServiceJourneyInterchange
    ] = field(
        default_factory=list,
        metadata={
            "name": "EstimatedServiceJourneyInterchange",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
