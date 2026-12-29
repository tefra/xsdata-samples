from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.book_book_type import (
    BookBookType,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.book_metadata import (
    BookMetadata,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.book_series_metadata import (
    BookSeriesMetadata,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.book_set_metadata import (
    BookSetMetadata,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.content_item import (
    ContentItem,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Book:
    """
    Container for all information about a single book.
    """

    class Meta:
        name = "book"
        namespace = "http://www.crossref.org/schema/5.5.0"

    book_metadata: BookMetadata | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    book_series_metadata: BookSeriesMetadata | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    book_set_metadata: BookSetMetadata | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    content_item: list[ContentItem] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    book_type: BookBookType = field(
        metadata={
            "type": "Attribute",
        }
    )
