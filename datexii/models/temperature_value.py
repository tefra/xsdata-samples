from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.data_value import DataValue
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class TemperatureValue(DataValue):
    temperature: float = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    temperature_value_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_temperatureValueExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
