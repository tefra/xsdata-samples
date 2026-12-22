from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extension_type import ExtensionType
from siri.models.tpeg_loc03_ilc_point_descriptor_subtype_enum import (
    TpegLoc03IlcPointDescriptorSubtypeEnum,
)
from siri.models.tpeg_point_descriptor import TpegPointDescriptor

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class TpegIlcPointDescriptor(TpegPointDescriptor):
    tpeg_ilc_point_descriptor_type: TpegLoc03IlcPointDescriptorSubtypeEnum = (
        field(
            metadata={
                "name": "tpegIlcPointDescriptorType",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            }
        )
    )
    tpeg_ilc_point_descriptor_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "tpegIlcPointDescriptorExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
