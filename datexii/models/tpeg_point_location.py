from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.direction_enum_2 import DirectionEnum2
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class TpegPointLocation:
    tpeg_direction: DirectionEnum2 = field(
        metadata={
            "name": "tpegDirection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    tpeg_point_location_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_tpegPointLocationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
