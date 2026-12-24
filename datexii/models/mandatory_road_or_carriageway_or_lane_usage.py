from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.type_of_regulation import TypeOfRegulation

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class MandatoryRoadOrCarriagewayOrLaneUsage(TypeOfRegulation):
    exclusive: bool | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    respect_mandatory_traffic: bool | None = field(
        default=None,
        metadata={
            "name": "respectMandatoryTraffic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    segregated_lanes: bool | None = field(
        default=None,
        metadata={
            "name": "segregatedLanes",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    contraflow_lane: bool | None = field(
        default=None,
        metadata={
            "name": "contraflowLane",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    other_obligation: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "otherObligation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    mandatory_road_or_carriageway_or_lane_usage_extension: (
        ExtensionType | None
    ) = field(
        default=None,
        metadata={
            "name": "_mandatoryRoadOrCarriagewayOrLaneUsageExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
