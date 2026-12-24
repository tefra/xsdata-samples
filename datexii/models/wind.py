from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.direction_bearing_value import DirectionBearingValue
from datexii.models.direction_compass_value import DirectionCompassValue
from datexii.models.extension_type import ExtensionType
from datexii.models.wind_speed_value import WindSpeedValue

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class Wind:
    wind_measurement_height: int | None = field(
        default=None,
        metadata={
            "name": "windMeasurementHeight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    wind_speed: WindSpeedValue | None = field(
        default=None,
        metadata={
            "name": "windSpeed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    maximum_wind_speed: WindSpeedValue | None = field(
        default=None,
        metadata={
            "name": "maximumWindSpeed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    wind_direction_bearing: DirectionBearingValue | None = field(
        default=None,
        metadata={
            "name": "windDirectionBearing",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    maximum_wind_direction_bearing: DirectionBearingValue | None = field(
        default=None,
        metadata={
            "name": "maximumWindDirectionBearing",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    wind_direction_compass: DirectionCompassValue | None = field(
        default=None,
        metadata={
            "name": "windDirectionCompass",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    maximum_wind_direction_compass: DirectionCompassValue | None = field(
        default=None,
        metadata={
            "name": "maximumWindDirectionCompass",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    wind_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_windExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
