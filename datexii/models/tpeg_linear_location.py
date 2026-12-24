from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.direction_enum_2 import DirectionEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.tpeg_loc01_linear_location_subtype_enum_2 import (
    TpegLoc01LinearLocationSubtypeEnum2,
)
from datexii.models.tpeg_point import TpegPoint

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class TpegLinearLocation:
    tpeg_direction: DirectionEnum2 = field(
        metadata={
            "name": "tpegDirection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    tpeg_linear_location_type: TpegLoc01LinearLocationSubtypeEnum2 = field(
        metadata={
            "name": "tpegLinearLocationType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    to: TpegPoint = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    from_value: TpegPoint = field(
        metadata={
            "name": "from",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    tpeg_linear_location_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_tpegLinearLocationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
