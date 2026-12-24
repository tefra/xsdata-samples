from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.lane_enum_2 import LaneEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class Lane:
    lane_number: int | None = field(
        default=None,
        metadata={
            "name": "laneNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    lane_usage: LaneEnum2 | None = field(
        default=None,
        metadata={
            "name": "laneUsage",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    lane_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_laneExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
