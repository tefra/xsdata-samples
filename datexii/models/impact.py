from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.delays import Delays
from datexii.models.impact_extension_type import ImpactExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class Impact:
    capacity_remaining: float | None = field(
        default=None,
        metadata={
            "name": "capacityRemaining",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    number_of_lanes_restricted: int | None = field(
        default=None,
        metadata={
            "name": "numberOfLanesRestricted",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    number_of_operational_lanes: int | None = field(
        default=None,
        metadata={
            "name": "numberOfOperationalLanes",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    residual_lane_width: float | None = field(
        default=None,
        metadata={
            "name": "residualLaneWidth",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    residual_road_width: float | None = field(
        default=None,
        metadata={
            "name": "residualRoadWidth",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    delays: Delays | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    impact_extension: ImpactExtensionType | None = field(
        default=None,
        metadata={
            "name": "_impactExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
