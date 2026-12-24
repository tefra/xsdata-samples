from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.percentage_value import PercentageValue

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class Humidity:
    relative_humidity: PercentageValue = field(
        metadata={
            "name": "relativeHumidity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    humidity_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_humidityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
