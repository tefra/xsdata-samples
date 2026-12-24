from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.match import Match
from npo.models.simple_match_type import SimpleMatchType

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class SimpleMatcherType:
    class Meta:
        name = "simpleMatcherType"

    value: str = field()
    fuzziness: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    semantic: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "doc": (
                "Whether the search must happen via the semantic "
                "vectorization. This is beta feature, which may not be "
                "enabled."
            ),
        },
    )
    match_type: SimpleMatchType | None = field(
        default=None,
        metadata={
            "name": "matchType",
            "type": "Attribute",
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
