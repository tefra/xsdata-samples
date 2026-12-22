from __future__ import annotations

from dataclasses import dataclass

from siri.models.vehicle_features_structure import VehicleFeaturesStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleFeature(VehicleFeaturesStructure):
    """
    Vehicle Feature description.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
