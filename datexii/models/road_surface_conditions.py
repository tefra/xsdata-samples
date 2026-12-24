from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.conditions import Conditions
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class RoadSurfaceConditions(Conditions):
    road_surface_conditions_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_roadSurfaceConditionsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
