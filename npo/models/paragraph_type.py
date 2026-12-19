from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.image_type_2 import ImageType2

__NAMESPACE__ = "urn:vpro:pages:2013"


@dataclass(kw_only=True)
class ParagraphType:
    class Meta:
        name = "paragraphType"

    title: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:pages:2013",
        },
    )
    body: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:pages:2013",
        },
    )
    image: ImageType2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:pages:2013",
        },
    )
