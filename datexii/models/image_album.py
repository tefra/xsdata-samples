from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ImageAlbum:
    logo_image: list[str] = field(
        default_factory=list,
        metadata={
            "name": "logoImage",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    photo: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    caption: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    image_album_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_imageAlbumExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
