from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extension_type import ExtensionType
from siri.models.temperature import Temperature
from siri.models.weather_value import WeatherValue

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class TemperatureInformation(WeatherValue):
    temperature: Temperature = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    temperature_information_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "temperatureInformationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
