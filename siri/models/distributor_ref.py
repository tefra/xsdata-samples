from __future__ import annotations

from dataclasses import dataclass

from siri.models.connecting_journey_ref_structure import (
    ConnectingJourneyRefStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DistributorRef(ConnectingJourneyRefStructure):
    """
    Reference to a feeder VEHICLE JOURNEY. (since SIRI 2.0).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
