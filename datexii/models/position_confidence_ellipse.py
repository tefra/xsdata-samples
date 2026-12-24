from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.position_confidence_coded_error_enum_2 import (
    PositionConfidenceCodedErrorEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class PositionConfidenceEllipse:
    semi_major_axis_length: float | None = field(
        default=None,
        metadata={
            "name": "semiMajorAxisLength",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    semi_major_axis_length_coded_error: (
        PositionConfidenceCodedErrorEnum2 | None
    ) = field(
        default=None,
        metadata={
            "name": "semiMajorAxisLengthCodedError",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    semi_minor_axis_length: float | None = field(
        default=None,
        metadata={
            "name": "semiMinorAxisLength",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    semi_minor_axis_length_coded_error: (
        PositionConfidenceCodedErrorEnum2 | None
    ) = field(
        default=None,
        metadata={
            "name": "semiMinorAxisLengthCodedError",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    semi_major_axis_orientation: int | None = field(
        default=None,
        metadata={
            "name": "semiMajorAxisOrientation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "min_inclusive": 0,
            "max_inclusive": 359,
        },
    )
    semi_major_axis_orientation_error: bool | None = field(
        default=None,
        metadata={
            "name": "semiMajorAxisOrientationError",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    position_confidence_ellipse_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_positionConfidenceEllipseExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
