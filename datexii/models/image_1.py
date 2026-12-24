from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.image_format_enum_4 import ImageFormatEnum4

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class Image1:
    class Meta:
        name = "Image"

    image_data: bytes = field(
        metadata={
            "name": "imageData",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "format": "base64",
        }
    )
    image_format: ImageFormatEnum4 = field(
        metadata={
            "name": "imageFormat",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        }
    )
    image_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_imageExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
