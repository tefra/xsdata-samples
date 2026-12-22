from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extension_type import ExtensionType
from siri.models.traffic_value import TrafficValue
from siri.models.vehicle_detection_time import VehicleDetectionTime
from siri.models.vehicle_headway import VehicleHeadway
from siri.models.vehicle_speed import VehicleSpeed

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class IndividualVehicleMeasurements(TrafficValue):
    vehicle_speed: VehicleSpeed | None = field(
        default=None,
        metadata={
            "name": "vehicleSpeed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    vehicle_detection_time: VehicleDetectionTime | None = field(
        default=None,
        metadata={
            "name": "vehicleDetectionTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    vehicle_headway: VehicleHeadway | None = field(
        default=None,
        metadata={
            "name": "vehicleHeadway",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    individual_vehicle_measurements_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "individualVehicleMeasurementsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
