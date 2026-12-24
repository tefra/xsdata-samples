from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class AxleCharacteristics:
    maximum_weight: float | None = field(
        default=None,
        metadata={
            "name": "maximumWeight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    minimum_weight: float | None = field(
        default=None,
        metadata={
            "name": "minimumWeight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    axle_characteristics_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_axleCharacteristicsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
