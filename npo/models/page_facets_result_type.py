from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.date_facet_result_item_type import DateFacetResultItemType
from npo.models.named_term_facet_result_item_type import (
    NamedTermFacetResultItemType,
)
from npo.models.page_genre_facet_result_item_type import (
    PageGenreFacetResultItemType,
)
from npo.models.term_facet_result_item_type import TermFacetResultItemType

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class PageFacetsResultType:
    class Meta:
        name = "pageFacetsResultType"

    sort_dates: list[DateFacetResultItemType | None] = field(
        default_factory=list,
        metadata={
            "name": "sortDates",
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
            "nillable": True,
        },
    )
    types: list[TermFacetResultItemType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
            "nillable": True,
        },
    )
    broadcasters: list[TermFacetResultItemType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
            "nillable": True,
        },
    )
    tags: list[TermFacetResultItemType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
            "nillable": True,
        },
    )
    keywords: list[TermFacetResultItemType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
            "nillable": True,
        },
    )
    genres: list[PageGenreFacetResultItemType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
            "nillable": True,
        },
    )
    portals: list[TermFacetResultItemType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
            "nillable": True,
        },
    )
    sections: list[TermFacetResultItemType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
            "nillable": True,
        },
    )
    relations: list[NamedTermFacetResultItemType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
            "nillable": True,
        },
    )
