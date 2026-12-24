from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class PositionAccuracy:
    accuracy_percentile50: float | None = field(
        default=None,
        metadata={
            "name": "accuracyPercentile50",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    accuracy_percentile75: float | None = field(
        default=None,
        metadata={
            "name": "accuracyPercentile75",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    accuracy_percentile95: float | None = field(
        default=None,
        metadata={
            "name": "accuracyPercentile95",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    position_accuracy_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_positionAccuracyExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
