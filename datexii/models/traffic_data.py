from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.basic_data import BasicData
from datexii.models.extension_type import ExtensionType
from datexii.models.vehicle_characteristics import VehicleCharacteristics

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class TrafficData(BasicData):
    for_vehicles_with_characteristics_of: VehicleCharacteristics | None = (
        field(
            default=None,
            metadata={
                "name": "forVehiclesWithCharacteristicsOf",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/roadTrafficData",
            },
        )
    )
    traffic_data_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficDataExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
