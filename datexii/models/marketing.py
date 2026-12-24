from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.image_album import ImageAlbum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class Marketing:
    web_url: list[str] = field(
        default_factory=list,
        metadata={
            "name": "webUrl",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    image_album: list[ImageAlbum] = field(
        default_factory=list,
        metadata={
            "name": "imageAlbum",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    marketing_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_marketingExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
