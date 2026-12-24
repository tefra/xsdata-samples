from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.speed_limit import SpeedLimit

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class WalkingSpeed(SpeedLimit):
    walking_speed_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_walkingSpeedExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
