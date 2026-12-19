from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.type_response_image_size_1 import TypeResponseImageSize1

__NAMESPACE__ = "http://www.travelport.com/schema/common_v52_0"


@dataclass(kw_only=True)
class MediaItem1:
    """
    Photos and other media urls for the property referenced above.
    """

    class Meta:
        name = "MediaItem"
        namespace = "http://www.travelport.com/schema/common_v52_0"

    caption: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    height: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    width: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    url: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    icon: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    size_code: TypeResponseImageSize1 | None = field(
        default=None,
        metadata={
            "name": "sizeCode",
            "type": "Attribute",
        },
    )
