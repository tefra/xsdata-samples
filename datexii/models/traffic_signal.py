from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.point_location import PointLocation
from datexii.models.reference import Reference

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class TrafficSignal:
    external_id: str | None = field(
        default=None,
        metadata={
            "name": "externalId",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
            "max_length": 1024,
        },
    )
    green_time_adjustment_override: float | None = field(
        default=None,
        metadata={
            "name": "greenTimeAdjustmentOverride",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    cycle_length_override: float | None = field(
        default=None,
        metadata={
            "name": "cycleLengthOverride",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    signal_group: Reference | None = field(
        default=None,
        metadata={
            "name": "signalGroup",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    notional_mid_point: PointLocation | None = field(
        default=None,
        metadata={
            "name": "notionalMidPoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    traffic_signal_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trafficSignalExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    index: int = field(
        metadata={
            "type": "Attribute",
        }
    )
