from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.doi import Doi
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.item_country import (
    ItemCountry,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.item_crawler import (
    ItemCrawler,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.item_link_header_relationship import (
    ItemLinkHeaderRelationship,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.resource import (
    Resource,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Item:
    """
    A container used to associate a URI with the DOI being registered.
    """

    class Meta:
        name = "item"
        namespace = "http://www.crossref.org/schema/5.5.0"

    doi: Doi | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    resource: Resource | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    crawler: ItemCrawler | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    label: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "min_length": 3,
            "max_length": 128,
        },
    )
    country: ItemCountry | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    link_header_relationship: ItemLinkHeaderRelationship | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
