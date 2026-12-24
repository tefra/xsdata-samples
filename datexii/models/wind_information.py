from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.weather_data import WeatherData
from datexii.models.wind import Wind

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class WindInformation(WeatherData):
    wind: Wind = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        }
    )
    wind_information_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_windInformationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
