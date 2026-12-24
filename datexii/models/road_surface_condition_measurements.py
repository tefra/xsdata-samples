from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.application_rate_value import ApplicationRateValue
from datexii.models.extension_type import ExtensionType
from datexii.models.floating_point_metre_distance_value import (
    FloatingPointMetreDistanceValue,
)
from datexii.models.friction_value import FrictionValue
from datexii.models.kilograms_concentration_value import (
    KilogramsConcentrationValue,
)
from datexii.models.percentage_value import PercentageValue
from datexii.models.temperature_below_or_above_road_surface import (
    TemperatureBelowOrAboveRoadSurface,
)
from datexii.models.temperature_value import TemperatureValue

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class RoadSurfaceConditionMeasurements:
    temperature_below_or_above_road_surface: list[
        TemperatureBelowOrAboveRoadSurface
    ] = field(
        default_factory=list,
        metadata={
            "name": "temperatureBelowOrAboveRoadSurface",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    road_surface_temperature: TemperatureValue | None = field(
        default=None,
        metadata={
            "name": "roadSurfaceTemperature",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    protection_temperature: TemperatureValue | None = field(
        default=None,
        metadata={
            "name": "protectionTemperature",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    de_icing_application_rate: ApplicationRateValue | None = field(
        default=None,
        metadata={
            "name": "deIcingApplicationRate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    de_icing_concentration: KilogramsConcentrationValue | None = field(
        default=None,
        metadata={
            "name": "deIcingConcentration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    friction: FrictionValue | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    depth_of_snow: FloatingPointMetreDistanceValue | None = field(
        default=None,
        metadata={
            "name": "depthOfSnow",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    water_film_thickness: FloatingPointMetreDistanceValue | None = field(
        default=None,
        metadata={
            "name": "waterFilmThickness",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    ice_layer_thickness: FloatingPointMetreDistanceValue | None = field(
        default=None,
        metadata={
            "name": "iceLayerThickness",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    ice_percentage: PercentageValue | None = field(
        default=None,
        metadata={
            "name": "icePercentage",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    road_surface_condition_measurements_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_roadSurfaceConditionMeasurementsExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/common",
            },
        )
    )
