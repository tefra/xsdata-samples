from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.highlight_type import HighlightType

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class SearchResultItem:
    class Meta:
        name = "searchResultItem"

    result: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    highlight: list[HighlightType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    score: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
