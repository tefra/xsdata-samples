from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class AxleWeight:
    axle_position_identifier: int = field(
        metadata={
            "name": "axlePositionIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    axle_weight: float | None = field(
        default=None,
        metadata={
            "name": "axleWeight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    maximum_permitted_axle_weight: float | None = field(
        default=None,
        metadata={
            "name": "maximumPermittedAxleWeight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    axle_weight_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_axleWeightExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
