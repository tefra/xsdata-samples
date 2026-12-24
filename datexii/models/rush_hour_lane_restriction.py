from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.type_of_regulation import TypeOfRegulation

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class RushHourLaneRestriction(TypeOfRegulation):
    clear_rush_hour_lane: bool | None = field(
        default=None,
        metadata={
            "name": "clearRushHourLane",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    rush_hour_lane_open: bool | None = field(
        default=None,
        metadata={
            "name": "rushHourLaneOpen",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    rush_hour_lane_restriction_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_rushHourLaneRestrictionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
