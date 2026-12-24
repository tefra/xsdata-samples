from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.tpeg_loc01_simple_point_location_subtype_enum_2 import (
    TpegLoc01SimplePointLocationSubtypeEnum2,
)
from datexii.models.tpeg_point import TpegPoint
from datexii.models.tpeg_point_location import TpegPointLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class TpegSimplePoint(TpegPointLocation):
    tpeg_simple_point_location_type: TpegLoc01SimplePointLocationSubtypeEnum2 = field(
        metadata={
            "name": "tpegSimplePointLocationType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    point: TpegPoint = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    tpeg_simple_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_tpegSimplePointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
