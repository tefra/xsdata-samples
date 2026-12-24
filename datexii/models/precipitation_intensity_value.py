from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.data_value import DataValue
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class PrecipitationIntensityValue(DataValue):
    millimetres_per_hour_intensity: float = field(
        metadata={
            "name": "millimetresPerHourIntensity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    precipitation_intensity_value_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_precipitationIntensityValueExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
