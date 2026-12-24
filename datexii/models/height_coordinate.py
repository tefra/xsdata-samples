from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.altitude_confidence import AltitudeConfidence
from datexii.models.extension_type import ExtensionType
from datexii.models.height_type_enum_2 import HeightTypeEnum2
from datexii.models.position_accuracy import PositionAccuracy

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class HeightCoordinate:
    height_value: float = field(
        metadata={
            "name": "heightValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    height_type: HeightTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "heightType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    altitude_confidence: AltitudeConfidence | None = field(
        default=None,
        metadata={
            "name": "altitudeConfidence",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    vertical_position_accuracy: PositionAccuracy | None = field(
        default=None,
        metadata={
            "name": "verticalPositionAccuracy",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    height_coordinate_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_heightCoordinateExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
