from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.data_value import DataValue
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class DirectionBearingValue(DataValue):
    direction_bearing: int = field(
        metadata={
            "name": "directionBearing",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "min_inclusive": 0,
            "max_inclusive": 359,
        }
    )
    direction_bearing_value_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_directionBearingValueExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
