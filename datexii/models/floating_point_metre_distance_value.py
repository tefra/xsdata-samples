from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.data_value import DataValue
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class FloatingPointMetreDistanceValue(DataValue):
    distance: float = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    floating_point_metre_distance_value_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_floatingPointMetreDistanceValueExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/common",
            },
        )
    )
