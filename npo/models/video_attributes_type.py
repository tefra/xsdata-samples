from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.aspect_ratio_enum import AspectRatioEnum
from npo.models.color_type import ColorType

__NAMESPACE__ = "urn:vpro:media:2009"


@dataclass(kw_only=True)
class VideoAttributesType:
    class Meta:
        name = "videoAttributesType"

    color: ColorType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:media:2009",
        },
    )
    video_coding: str | None = field(
        default=None,
        metadata={
            "name": "videoCoding",
            "type": "Element",
            "namespace": "urn:vpro:media:2009",
        },
    )
    aspect_ratio: AspectRatioEnum | None = field(
        default=None,
        metadata={
            "name": "aspectRatio",
            "type": "Element",
            "namespace": "urn:vpro:media:2009",
        },
    )
    height: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    heigth: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "doc": "This obviously is a typo.",
        },
    )
    width: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
