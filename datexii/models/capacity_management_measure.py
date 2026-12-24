from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.capacity_management_action_enum_2 import (
    CapacityManagementActionEnum2,
)
from datexii.models.capacity_management_measure_enum_2 import (
    CapacityManagementMeasureEnum2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.location_reference import LocationReference
from datexii.models.multilingual_string import MultilingualString
from datexii.models.traffic_signal import TrafficSignal

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class CapacityManagementMeasure:
    measure: CapacityManagementMeasureEnum2 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        }
    )
    action: list[CapacityManagementActionEnum2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    default_green_time_adjustment: float | None = field(
        default=None,
        metadata={
            "name": "defaultGreenTimeAdjustment",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    default_cycle_length: float | None = field(
        default=None,
        metadata={
            "name": "defaultCycleLength",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    recommended_speed: float | None = field(
        default=None,
        metadata={
            "name": "recommendedSpeed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    affected_location: list[LocationReference] = field(
        default_factory=list,
        metadata={
            "name": "affectedLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    traffic_signal: list[TrafficSignal] = field(
        default_factory=list,
        metadata={
            "name": "trafficSignal",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    capacity_management_measure_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_capacityManagementMeasureExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
