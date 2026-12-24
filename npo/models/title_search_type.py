from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.match import Match
from npo.models.owner_type_enum import OwnerTypeEnum
from npo.models.standard_match_type import StandardMatchType
from npo.models.textual_type_enum import TextualTypeEnum

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class TitleSearchType:
    class Meta:
        name = "titleSearchType"

    value: str | None = field(
        metadata={
            "nillable": True,
        }
    )
    owner: OwnerTypeEnum | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: TextualTypeEnum | None = field(
        default=None,
        metadata={
            "name": "type",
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
