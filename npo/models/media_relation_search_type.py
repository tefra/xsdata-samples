from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.extended_text_matcher_list_type import (
    ExtendedTextMatcherListType,
)
from npo.models.match import Match
from npo.models.text_matcher_list_type import TextMatcherListType

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class MediaRelationSearchType:
    class Meta:
        name = "mediaRelationSearchType"

    types: TextMatcherListType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    broadcasters: TextMatcherListType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    values: ExtendedTextMatcherListType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    uri_refs: TextMatcherListType | None = field(
        default=None,
        metadata={
            "name": "uriRefs",
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    match: Match | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "doc": (
                "The match type. If not specified, the default is MUST. But it"
                " can also be SHOULD or NOT."
            ),
        },
    )
