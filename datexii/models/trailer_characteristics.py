from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.gross_trailer_weight_characteristics import (
    GrossTrailerWeightCharacteristics,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class TrailerCharacteristics:
    gross_trailer_weight_characteristics: list[
        GrossTrailerWeightCharacteristics
    ] = field(
        default_factory=list,
        metadata={
            "name": "grossTrailerWeightCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
            "max_occurs": 2,
        },
    )
    trailer_characteristics_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_trailerCharacteristicsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
