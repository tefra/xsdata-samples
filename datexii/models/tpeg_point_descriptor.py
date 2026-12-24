from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.tpeg_descriptor import TpegDescriptor

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class TpegPointDescriptor(TpegDescriptor):
    tpeg_point_descriptor_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_tpegPointDescriptorExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
