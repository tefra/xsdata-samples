from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.floating_point_metre_distance_value import (
    FloatingPointMetreDistanceValue,
)
from datexii.models.precipitation_intensity_enum_2 import (
    PrecipitationIntensityEnum2,
)
from datexii.models.precipitation_intensity_value import (
    PrecipitationIntensityValue,
)
from datexii.models.precipitation_type_enum_2 import PrecipitationTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class PrecipitationDetail:
    precipitation_type: PrecipitationTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "precipitationType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    precipitation_intensity_grade: PrecipitationIntensityEnum2 | None = field(
        default=None,
        metadata={
            "name": "precipitationIntensityGrade",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    precipitation_intensity: PrecipitationIntensityValue | None = field(
        default=None,
        metadata={
            "name": "precipitationIntensity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    deposition_depth: FloatingPointMetreDistanceValue | None = field(
        default=None,
        metadata={
            "name": "depositionDepth",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    precipitation_detail_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_precipitationDetailExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
