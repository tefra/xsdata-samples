from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.gtaa_status_type import GtaaStatusType

__NAMESPACE__ = "urn:vpro:media:2009"


@dataclass(kw_only=True)
class TopicType:
    class Meta:
        name = "topicType"

    name: str = field(
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:media:2009",
        }
    )
    scope_note: list[str] = field(
        default_factory=list,
        metadata={
            "name": "scopeNote",
            "type": "Element",
            "namespace": "urn:vpro:media:2009",
        },
    )
    gtaa_uri: str | None = field(
        default=None,
        metadata={
            "name": "gtaaUri",
            "type": "Attribute",
        },
    )
    gtaa_status: GtaaStatusType | None = field(
        default=None,
        metadata={
            "name": "gtaaStatus",
            "type": "Attribute",
        },
    )
