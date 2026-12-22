from __future__ import annotations

from dataclasses import dataclass

from siri.models.vehicle_features_request_structure import (
    VehicleFeaturesRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleFeaturesRequest(VehicleFeaturesRequestStructure):
    """
    Requests a list of the Vehicle Features covered by a Producer.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
