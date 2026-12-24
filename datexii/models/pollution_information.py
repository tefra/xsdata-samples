from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.pollution import Pollution
from datexii.models.weather_data import WeatherData

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class PollutionInformation(WeatherData):
    pollution: list[Pollution] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
            "min_occurs": 1,
        },
    )
    pollution_information_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_pollutionInformationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
