from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.type_response_image_size_6 import TypeResponseImageSize6

__NAMESPACE__ = "http://www.travelport.com/schema/common_v38_0"


@dataclass(kw_only=True)
class MediaItem6:
    """
    Photos and other media urls for the property referenced above.
    """

    class Meta:
        name = "MediaItem"
        namespace = "http://www.travelport.com/schema/common_v38_0"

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
    size_code: TypeResponseImageSize6 | None = field(
        default=None,
        metadata={
            "name": "sizeCode",
            "type": "Attribute",
        },
    )
