from __future__ import annotations

from dataclasses import dataclass

from siri.models.estimated_service_journey_interchange_structure import (
    EstimatedServiceJourneyInterchangeStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedServiceJourneyInterchange(
    EstimatedServiceJourneyInterchangeStructure
):
    """
    A real-time SERVICE JOURNEY INTERCHANGE that may be made between the
    stops of two monitored journeys.

    It includes the current real-time predicted transfer and wait times.
    (since SIRI 2.0).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
