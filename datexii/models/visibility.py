from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.integer_metre_distance_value import (
    IntegerMetreDistanceValue,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class Visibility:
    minimum_visibility_distance: IntegerMetreDistanceValue = field(
        metadata={
            "name": "minimumVisibilityDistance",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    visibility_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_visibilityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
