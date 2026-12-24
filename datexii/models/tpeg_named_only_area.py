from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.tpeg_area_descriptor import TpegAreaDescriptor
from datexii.models.tpeg_area_location import TpegAreaLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class TpegNamedOnlyArea(TpegAreaLocation):
    name: list[TpegAreaDescriptor] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "min_occurs": 1,
        },
    )
    tpeg_named_only_area_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_tpegNamedOnlyAreaExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
