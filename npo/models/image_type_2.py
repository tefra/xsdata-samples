from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.image_type_enum import ImageTypeEnum
from npo.models.license_enum import LicenseEnum

__NAMESPACE__ = "urn:vpro:pages:2013"


@dataclass(kw_only=True)
class ImageType2:
    class Meta:
        name = "imageType"

    title: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:pages:2013",
        },
    )
    description: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:pages:2013",
        },
    )
    credits: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:pages:2013",
        },
    )
    source: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:pages:2013",
        },
    )
    source_name: str | None = field(
        default=None,
        metadata={
            "name": "sourceName",
            "type": "Element",
            "namespace": "urn:vpro:pages:2013",
        },
    )
    license: LicenseEnum | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:pages:2013",
        },
    )
    type_value: ImageTypeEnum | None = field(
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
