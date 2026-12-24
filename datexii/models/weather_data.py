from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.basic_data import BasicData
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class WeatherData(BasicData):
    weather_data_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_weatherDataExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
