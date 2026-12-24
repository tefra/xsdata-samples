from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.visibility import Visibility
from datexii.models.weather_data import WeatherData

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class VisibilityInformation(WeatherData):
    visibility: Visibility = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        }
    )
    visibility_information_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_visibilityInformationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
