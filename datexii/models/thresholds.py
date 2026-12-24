from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class Thresholds:
    lower_threshold: int | None = field(
        default=None,
        metadata={
            "name": "lowerThreshold",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    upper_threshold: int | None = field(
        default=None,
        metadata={
            "name": "upperThreshold",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    lower_threshold_in_percent: float | None = field(
        default=None,
        metadata={
            "name": "lowerThresholdInPercent",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    upper_threshold_in_percent: float | None = field(
        default=None,
        metadata={
            "name": "upperThresholdInPercent",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    boundary_values_excluded: bool | None = field(
        default=None,
        metadata={
            "name": "boundaryValuesExcluded",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    thresholds_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_thresholdsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
