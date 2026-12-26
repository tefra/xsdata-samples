from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.image_content_enumeration import ImageContentEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ImageStructure:
    """
    Type for image.

    :ivar image_ref_or_image_binary:
    :ivar image_content: Categorisation of image content.
    """

    image_ref_or_image_binary: str | bytes = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ImageRef",
                    "type": str,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ImageBinary",
                    "type": bytes,
                    "namespace": "http://www.siri.org.uk/siri",
                    "format": "base64",
                },
            ),
        }
    )
    image_content: ImageContentEnumeration | None = field(
        default=None,
        metadata={
            "name": "ImageContent",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
