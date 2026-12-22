from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_points_delivery_structure import (
    StopPointsDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopPointsDelivery(StopPointsDeliveryStructure):
    """
    Returns basic details about the STOP POINTs/places covered by a
    service.

    Answers a StopPointsRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
