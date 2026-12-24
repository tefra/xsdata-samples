from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.pressure import Pressure
from datexii.models.weather_data import WeatherData

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class PressureInformation(WeatherData):
    pressure: Pressure = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        }
    )
    pressure_information_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_pressureInformationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
