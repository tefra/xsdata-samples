from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.temperature_value import TemperatureValue

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class TemperatureBelowOrAboveRoadSurface:
    height_below_or_above_road_surface: float = field(
        metadata={
            "name": "heightBelowOrAboveRoadSurface",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    temperature_below_or_above_road_surface: TemperatureValue = field(
        metadata={
            "name": "temperatureBelowOrAboveRoadSurface",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    temperature_below_or_above_road_surface_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_temperatureBelowOrAboveRoadSurfaceExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/common",
            },
        )
    )
