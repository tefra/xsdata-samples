from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.tpeg_loc03_other_point_descriptor_subtype_enum_2 import (
    TpegLoc03OtherPointDescriptorSubtypeEnum2,
)
from datexii.models.tpeg_point_descriptor import TpegPointDescriptor

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class TpegOtherPointDescriptor(TpegPointDescriptor):
    tpeg_other_point_descriptor_type: TpegLoc03OtherPointDescriptorSubtypeEnum2 = field(
        metadata={
            "name": "tpegOtherPointDescriptorType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    tpeg_other_point_descriptor_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_tpegOtherPointDescriptorExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
