from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.axle_characteristics import AxleCharacteristics
from datexii.models.axle_flow_value import AxleFlowValue
from datexii.models.daily_traffic_flow_value import DailyTrafficFlowValue
from datexii.models.extension_type import ExtensionType
from datexii.models.pcu_flow_value import PcuFlowValue
from datexii.models.percentage_value import PercentageValue
from datexii.models.traffic_data import TrafficData
from datexii.models.vehicle_flow_value import VehicleFlowValue

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class TrafficFlow(TrafficData):
    axle_flow: AxleFlowValue | None = field(
        default=None,
        metadata={
            "name": "axleFlow",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    pcu_flow: PcuFlowValue | None = field(
        default=None,
        metadata={
            "name": "pcuFlow",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    percentage_long_vehicles: PercentageValue | None = field(
        default=None,
        metadata={
            "name": "percentageLongVehicles",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    vehicle_flow: VehicleFlowValue | None = field(
        default=None,
        metadata={
            "name": "vehicleFlow",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    normally_expected_flow: VehicleFlowValue | None = field(
        default=None,
        metadata={
            "name": "normallyExpectedFlow",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    annual_average_daily_traffic: DailyTrafficFlowValue | None = field(
        default=None,
        metadata={
            "name": "annualAverageDailyTraffic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    monthly_average_daily_traffic: DailyTrafficFlowValue | None = field(
        default=None,
        metadata={
            "name": "monthlyAverageDailyTraffic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    axle_characteristics: AxleCharacteristics | None = field(
        default=None,
        metadata={
            "name": "axleCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    traffic_flow_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficFlowExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
