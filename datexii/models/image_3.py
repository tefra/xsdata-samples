from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.image_format_enum_6 import ImageFormatEnum6

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class Image3:
    class Meta:
        name = "Image"

    image_data: bytes = field(
        metadata={
            "name": "imageData",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "format": "base64",
        }
    )
    image_format: ImageFormatEnum6 = field(
        metadata={
            "name": "imageFormat",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    image_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_imageExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
