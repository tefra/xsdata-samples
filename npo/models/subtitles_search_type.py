from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.match import Match
from npo.models.simple_matcher_type import SimpleMatcherType
from npo.models.text_matcher_list_type import TextMatcherListType

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class SubtitlesSearchType:
    class Meta:
        name = "subtitlesSearchType"

    text: SimpleMatcherType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    mids: TextMatcherListType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    types: TextMatcherListType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    languages: TextMatcherListType | None = field(
        default=None,
        metadata={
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
