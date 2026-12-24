from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.date_range_matcher_list_type import DateRangeMatcherListType
from npo.models.extended_text_matcher_list_type import (
    ExtendedTextMatcherListType,
)
from npo.models.match import Match
from npo.models.page_association_search_list_type import (
    PageAssociationSearchListType,
)
from npo.models.page_relation_search_list_type import (
    PageRelationSearchListType,
)
from npo.models.simple_matcher_type import SimpleMatcherType
from npo.models.text_matcher_list_type import TextMatcherListType

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class PagesSearchType:
    class Meta:
        name = "pagesSearchType"

    text: SimpleMatcherType | None = field(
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
    types: TextMatcherListType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    portals: TextMatcherListType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    sections: TextMatcherListType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    genres: TextMatcherListType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    tags: ExtendedTextMatcherListType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    keywords: ExtendedTextMatcherListType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    sort_dates: DateRangeMatcherListType | None = field(
        default=None,
        metadata={
            "name": "sortDates",
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    last_modified_dates: DateRangeMatcherListType | None = field(
        default=None,
        metadata={
            "name": "lastModifiedDates",
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    creation_dates: DateRangeMatcherListType | None = field(
        default=None,
        metadata={
            "name": "creationDates",
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    publish_dates: DateRangeMatcherListType | None = field(
        default=None,
        metadata={
            "name": "publishDates",
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    relations: PageRelationSearchListType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    links: PageAssociationSearchListType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    referrals: PageAssociationSearchListType | None = field(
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
