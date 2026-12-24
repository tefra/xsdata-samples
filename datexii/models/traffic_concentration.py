from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.percentage_value import PercentageValue
from datexii.models.traffic_data import TrafficData
from datexii.models.traffic_density_value import TrafficDensityValue

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class TrafficConcentration(TrafficData):
    density: TrafficDensityValue | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    occupancy: PercentageValue | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    traffic_concentration_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficConcentrationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
