from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.match import Match
from npo.models.standard_match_type import StandardMatchType

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class ExtendedMatcherType:
    class Meta:
        name = "extendedMatcherType"

    value: str = field()
    fuzziness: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    match_type: StandardMatchType | None = field(
        default=None,
        metadata={
            "name": "matchType",
            "type": "Attribute",
        },
    )
    case_sensitive: bool | None = field(
        default=None,
        metadata={
            "name": "caseSensitive",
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
