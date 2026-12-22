from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.basic_data_value import BasicDataValue
from siri.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class WeatherValue(BasicDataValue):
    weather_value_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "weatherValueExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
