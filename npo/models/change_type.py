from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from npo.models.base_media_type import BaseMediaType
from npo.models.publication_reason_type import PublicationReasonType

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class ChangeType:
    class Meta:
        name = "changeType"

    reasons: ChangeType.Reasons | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    media: BaseMediaType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    publish_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "publishDate",
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    deleted: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    tail: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    sequence: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    revision: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    merged_to: str | None = field(
        default=None,
        metadata={
            "name": "mergedTo",
            "type": "Attribute",
        },
    )
    real_publish_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "realPublishDate",
            "type": "Attribute",
        },
    )
    mid: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class Reasons:
        reason: list[PublicationReasonType] = field(
            default_factory=list,
            metadata={
                "type": "Element",
                "namespace": "urn:vpro:api:2013",
            },
        )
