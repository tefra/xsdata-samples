from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_points_discovery_request_structure import (
    StopPointsDiscoveryRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopPointsRequest(StopPointsDiscoveryRequestStructure):
    """
    Requests a list of the STOP POINTs and places covered by a Producer.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
