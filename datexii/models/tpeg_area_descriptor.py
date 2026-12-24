from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.tpeg_descriptor import TpegDescriptor
from datexii.models.tpeg_loc03_area_descriptor_subtype_enum_2 import (
    TpegLoc03AreaDescriptorSubtypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class TpegAreaDescriptor(TpegDescriptor):
    tpeg_area_descriptor_type: TpegLoc03AreaDescriptorSubtypeEnum2 = field(
        metadata={
            "name": "tpegAreaDescriptorType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    tpeg_area_descriptor_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_tpegAreaDescriptorExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
