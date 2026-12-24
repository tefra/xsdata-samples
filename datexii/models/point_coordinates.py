from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.height_coordinate import HeightCoordinate
from datexii.models.position_accuracy import PositionAccuracy
from datexii.models.position_confidence_ellipse import (
    PositionConfidenceEllipse,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class PointCoordinates:
    latitude: float = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    longitude: float = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    height_coordinate: list[HeightCoordinate] = field(
        default_factory=list,
        metadata={
            "name": "heightCoordinate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "max_occurs": 3,
        },
    )
    position_confidence_ellipse: PositionConfidenceEllipse | None = field(
        default=None,
        metadata={
            "name": "positionConfidenceEllipse",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    horizontal_position_accuracy: PositionAccuracy | None = field(
        default=None,
        metadata={
            "name": "horizontalPositionAccuracy",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    point_coordinates_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_pointCoordinatesExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
