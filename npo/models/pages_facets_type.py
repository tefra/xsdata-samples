from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.date_range_facets_type import DateRangeFacetsType
from npo.models.extended_page_facet_type import ExtendedPageFacetType
from npo.models.page_facet_type import PageFacetType
from npo.models.page_relation_facet_list_type import PageRelationFacetListType
from npo.models.page_searchable_term_facet_type import (
    PageSearchableTermFacetType,
)
from npo.models.pages_search_type import PagesSearchType

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class PagesFacetsType:
    class Meta:
        name = "pagesFacetsType"

    sort_dates: DateRangeFacetsType | None = field(
        default=None,
        metadata={
            "name": "sortDates",
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    broadcasters: PageFacetType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    types: PageFacetType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    tags: ExtendedPageFacetType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    keywords: ExtendedPageFacetType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    genres: PageSearchableTermFacetType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    portals: PageFacetType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    sections: PageFacetType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    relations: PageRelationFacetListType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    filter: PagesSearchType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
