from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.doi import Doi
from crossref.models.org.crossref.schema.pkg_5.pkg_5.full_title import (
    FullTitle,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.isbn import Isbn
from crossref.models.org.crossref.schema.pkg_5.pkg_5.issn import Issn

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Publication:
    """
    Used to define a publication (book, journal, etc.) for pending
    publication content.

    A title must be supplied, as well as an ISSN, ISBN, or title-level DOI.
    """

    class Meta:
        name = "publication"
        namespace = "http://www.crossref.org/schema/5.5.0"

    full_title: list[FullTitle] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
            "max_occurs": 10,
        },
    )
    issn: Issn | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    isbn: Isbn | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    doi: Doi | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
