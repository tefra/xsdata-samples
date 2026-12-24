from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.temperature_value import TemperatureValue

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class Temperature:
    air_temperature: TemperatureValue | None = field(
        default=None,
        metadata={
            "name": "airTemperature",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    dew_point_temperature: TemperatureValue | None = field(
        default=None,
        metadata={
            "name": "dewPointTemperature",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    maximum_temperature: TemperatureValue | None = field(
        default=None,
        metadata={
            "name": "maximumTemperature",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    minimum_temperature: TemperatureValue | None = field(
        default=None,
        metadata={
            "name": "minimumTemperature",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    temperature_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_temperatureExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
