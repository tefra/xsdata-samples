from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.image_format_enum_5 import ImageFormatEnum5

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class Image2:
    class Meta:
        name = "Image"

    image_data: bytes = field(
        metadata={
            "name": "imageData",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "format": "base64",
        }
    )
    image_format: ImageFormatEnum5 = field(
        metadata={
            "name": "imageFormat",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    image_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_imageExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
