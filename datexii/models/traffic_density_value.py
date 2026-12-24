from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.data_value import DataValue
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class TrafficDensityValue(DataValue):
    density_of_vehicles: int = field(
        metadata={
            "name": "densityOfVehicles",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        }
    )
    traffic_density_value_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficDensityValueExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
