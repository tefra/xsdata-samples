from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.tpeg_loc01_framed_point_location_subtype_enum_2 import (
    TpegLoc01FramedPointLocationSubtypeEnum2,
)
from datexii.models.tpeg_non_junction_point import TpegNonJunctionPoint
from datexii.models.tpeg_point import TpegPoint
from datexii.models.tpeg_point_location import TpegPointLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class TpegFramedPoint(TpegPointLocation):
    tpeg_framed_point_location_type: TpegLoc01FramedPointLocationSubtypeEnum2 = field(
        metadata={
            "name": "tpegFramedPointLocationType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    framed_point: TpegNonJunctionPoint = field(
        metadata={
            "name": "framedPoint",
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
    tpeg_framed_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_tpegFramedPointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
