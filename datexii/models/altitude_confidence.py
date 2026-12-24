from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.altitude_accuracy_enum_2 import AltitudeAccuracyEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.position_confidence_coded_error_enum_2 import (
    PositionConfidenceCodedErrorEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class AltitudeConfidence:
    altitude_accuracy_coded_value: AltitudeAccuracyEnum2 | None = field(
        default=None,
        metadata={
            "name": "altitudeAccuracyCodedValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    altitude_accuracy_coded_error: PositionConfidenceCodedErrorEnum2 | None = (
        field(
            default=None,
            metadata={
                "name": "altitudeAccuracyCodedError",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/locationReferencing",
            },
        )
    )
    altitude_confidence_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_altitudeConfidenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
