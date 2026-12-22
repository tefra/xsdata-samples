from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.basic_data_value import BasicDataValue
from siri.models.extension_type import ExtensionType
from siri.models.vehicle_characteristics import VehicleCharacteristics

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class TrafficValue(BasicDataValue):
    for_vehicles_with_characteristics_of: VehicleCharacteristics | None = (
        field(
            default=None,
            metadata={
                "name": "forVehiclesWithCharacteristicsOf",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            },
        )
    )
    traffic_value_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "trafficValueExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
