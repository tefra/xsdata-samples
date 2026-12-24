from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.tpeg_height import TpegHeight
from datexii.models.tpeg_loc01_area_location_subtype_enum_2 import (
    TpegLoc01AreaLocationSubtypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class TpegAreaLocation:
    tpeg_area_location_type: TpegLoc01AreaLocationSubtypeEnum2 = field(
        metadata={
            "name": "tpegAreaLocationType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    tpeg_height: TpegHeight | None = field(
        default=None,
        metadata={
            "name": "tpegHeight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    tpeg_area_location_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_tpegAreaLocationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
