from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.collection_multi_resolution import (
    CollectionMultiResolution,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.collection_property import (
    CollectionProperty,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.item import Item

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Collection:
    """
    Container for item elements containing non-primary URIs associated with
    the item being registered.

    Collections are supported for the following (defined in the property
    attribute):

    - list-based: Multiple Resolution, more info:
      https://www.crossref.org/education/content-registration/creating-and-managing-dois/multiple-resolution/
    - country-based: more info:
      https://www.crossref.org/education/content-registration/creating-and-managing-dois/multiple-resolution/#00130
    - crawler-based: for Similarity Check URLs, more info:
      https://www.crossref.org/education/similarity-check/participate/urls-for-new-deposits/
    - text-mining: supply specific URLs for text and data mining, more
      info:
      https://www.crossref.org/education/retrieve-metadata/rest-api/text-and-data-mining-for-members/
    - unspecified: can be used for additional URLs
    - syndication: identifies resources to be used for syndication
    - link-header: identifies resources to be used as an endpoint
    """

    class Meta:
        name = "collection"
        namespace = "http://www.crossref.org/schema/5.5.0"

    item: list[Item] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    property: CollectionProperty = field(
        metadata={
            "type": "Attribute",
        }
    )
    multi_resolution: CollectionMultiResolution | None = field(
        default=None,
        metadata={
            "name": "multi-resolution",
            "type": "Attribute",
        },
    )
